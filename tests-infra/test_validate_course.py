"""Tests para ``validate_course.py``.

El script de validacion es la puerta de entrada del CI: si tiene un
bug, todo el pipeline confia en algo incorrecto. Estos tests cubren
las cuatro responsabilidades del script:

1. ``TestCase`` / ``TestSuite``: agregacion correcta de fallos.
2. ``_run_case``: que capture excepciones y mida tiempo.
3. ``write_junit_xml``: que produzca XML JUnit valido y consumible
   por GitLab CI.
4. ``validate_*`` (estructura, root, python): que detecten archivos
   faltantes en un sandbox sin contaminar el repo real.

Convencion: todos los tests usan ``tmp_path`` y ``monkeypatch.chdir``
para correr en un directorio temporal. **No mutamos el repo del curso**.
"""

from __future__ import annotations

import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

# scripts/ no es paquete; lo agregamos al sys.path para importar el modulo.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import validate_course as vc  # noqa: E402


# ---------------------------------------------------------------------------
# TestCase / TestSuite (agregacion)
# ---------------------------------------------------------------------------
class TestTestCase:
    def test_default_case_is_passing(self):
        case = vc.TestCase("cls", "name")
        assert case.failure is None
        assert case.time == 0.0

    def test_fail_records_message(self):
        case = vc.TestCase("cls", "name")
        case.fail("something broke")
        assert case.failure == "something broke"


class TestTestSuite:
    def test_empty_suite_has_zero_tests_and_failures(self):
        suite = vc.TestSuite("empty")
        assert suite.tests == 0
        assert suite.failures == 0

    def test_failures_counts_only_failed_cases(self):
        suite = vc.TestSuite("mixed")
        ok = vc.TestCase("c", "ok")
        ko = vc.TestCase("c", "ko")
        ko.fail("nope")
        suite.add(ok)
        suite.add(ko)
        assert suite.tests == 2
        assert suite.failures == 1


# ---------------------------------------------------------------------------
# _run_case
# ---------------------------------------------------------------------------
class TestRunCase:
    def test_passing_check_records_no_failure(self):
        suite = vc.TestSuite("s")
        ok, case = vc._run_case(suite, "cls", "ok", lambda: (True, ""))
        assert ok is True
        assert case.failure is None
        assert case in suite.cases

    def test_failing_check_records_message(self):
        suite = vc.TestSuite("s")
        ok, case = vc._run_case(suite, "cls", "ko", lambda: (False, "missing"))
        assert ok is False
        assert case.failure == "missing"

    def test_failing_check_with_empty_message_uses_default(self):
        # El script usa "check fallo sin mensaje" como fallback
        # cuando el check devuelve un mensaje vacio. Validamos
        # ese contrato porque GitLab muestra el mensaje en la UI.
        suite = vc.TestSuite("s")
        _, case = vc._run_case(suite, "cls", "ko", lambda: (False, ""))
        assert case.failure == "check fallo sin mensaje"

    def test_check_raising_exception_is_caught(self):
        suite = vc.TestSuite("s")

        def boom():
            raise RuntimeError("boom")

        ok, case = vc._run_case(suite, "cls", "exploded", boom)
        assert ok is False
        # El mensaje debe contener la excepcion para que el alumno
        # pueda diagnosticar; si el script tragara el error sin
        # exponerlo, perderiamos el modo de fallo.
        assert "boom" in case.failure
        assert "Excepcion inesperada" in case.failure

    def test_records_elapsed_time(self):
        suite = vc.TestSuite("s")
        _, case = vc._run_case(suite, "cls", "fast", lambda: (True, ""))
        # ``time.perf_counter`` siempre avanza, asi que cualquier
        # valor >= 0 es valido (no fijamos un minimo para no hacer
        # el test fragil en CI con relojes monotonicos rapidos).
        assert case.time >= 0


# ---------------------------------------------------------------------------
# write_junit_xml
# ---------------------------------------------------------------------------
class TestWriteJunitXml:
    def _build_suite_with_cases(self, *, with_failure: bool) -> vc.TestSuite:
        suite = vc.TestSuite("demo")
        ok = vc.TestCase("cls", "ok")
        suite.add(ok)
        if with_failure:
            ko = vc.TestCase("cls", "ko")
            ko.fail("explicacion del fallo")
            suite.add(ko)
        return suite

    def test_xml_is_well_formed_and_has_root_testsuites(self, tmp_path: Path):
        suite = self._build_suite_with_cases(with_failure=False)
        out = tmp_path / "report.xml"
        vc.write_junit_xml([suite], out)
        # Parseamos el XML producido: si esto no lanza, es well-formed.
        root = ET.parse(out).getroot()
        assert root.tag == "testsuites"
        assert root.attrib["name"] == "validate_course"
        assert root.attrib["tests"] == "1"
        assert root.attrib["failures"] == "0"

    def test_aggregates_totals_across_suites(self, tmp_path: Path):
        s1 = self._build_suite_with_cases(with_failure=True)
        s2 = self._build_suite_with_cases(with_failure=False)
        out = tmp_path / "report.xml"
        vc.write_junit_xml([s1, s2], out)
        root = ET.parse(out).getroot()
        # 2 cases (s1 ok+ko) + 1 case (s2 ok) = 3 tests, 1 fallo.
        assert root.attrib["tests"] == "3"
        assert root.attrib["failures"] == "1"

    def test_failed_case_contains_failure_element_with_message(self, tmp_path: Path):
        suite = self._build_suite_with_cases(with_failure=True)
        out = tmp_path / "report.xml"
        vc.write_junit_xml([suite], out)
        root = ET.parse(out).getroot()
        failures = root.findall(".//failure")
        assert len(failures) == 1
        assert "explicacion" in failures[0].attrib["message"]
        # GitLab usa tanto el message attr como el text del nodo;
        # el script duplica la info en ambos para compatibilidad.
        assert "explicacion" in (failures[0].text or "")

    def test_failure_message_attribute_is_truncated_to_200_chars(self, tmp_path: Path):
        # El script trunca a 200 chars el atributo ``message`` para
        # no romper viewers que lo trunquen feo. El texto completo
        # va en el body. Validamos ese contrato.
        suite = vc.TestSuite("long")
        case = vc.TestCase("cls", "long")
        long_msg = "x" * 500
        case.fail(long_msg)
        suite.add(case)
        out = tmp_path / "report.xml"
        vc.write_junit_xml([suite], out)
        root = ET.parse(out).getroot()
        fail_el = root.find(".//failure")
        assert len(fail_el.attrib["message"]) == 200
        assert len(fail_el.text) == 500


# ---------------------------------------------------------------------------
# validate_* funciones (sandbox con tmp_path)
# ---------------------------------------------------------------------------
@pytest.fixture
def sandbox(tmp_path: Path, monkeypatch) -> Path:
    """Crea un directorio temporal con la estructura completa que
    ``validate_course`` espera, y hace ``chdir`` ahi.

    Cada test puede borrar/agregar archivos para inducir el caso que
    quiera validar, sin afectar el repo real.
    """
    # Crear todos los modulos requeridos con README y init_module.
    for module in vc.REQUIRED_MODULES:
        mod_dir = tmp_path / module
        mod_dir.mkdir(parents=True)
        for required in vc.REQUIRED_FILES_PER_MODULE:
            (mod_dir / required).write_text("# stub\n", encoding="utf-8")
    # Archivos de raiz que validate_root_files espera.
    for root_file in (
        "README.md",
        "scripts/setup_inicial.py",
        "requirements-master.txt",
        ".gitlab-ci.yml",
        "pyproject.toml",
        "package.json",
        ".gitignore",
    ):
        full = tmp_path / root_file
        full.parent.mkdir(parents=True, exist_ok=True)
        full.write_text("stub\n", encoding="utf-8")
    # Scripts python que validate_python_files espera.
    for script in (
        "scripts/setup_inicial.py",
        "scripts/validate_course.py",
        "scripts/init_module.py",
        "scripts/run_pipeline_local.py",
    ):
        full = tmp_path / script
        full.parent.mkdir(parents=True, exist_ok=True)
        full.write_text("# stub\n", encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    return tmp_path


class TestValidateCourseStructure:
    def test_returns_true_when_all_modules_present(self, sandbox):
        suite = vc.TestSuite("modules")
        assert vc.validate_course_structure(suite) is True
        # No debe haber fallos: cada modulo aporta 1 case "exists" +
        # N cases por archivo requerido. Verificamos que ninguno
        # quedo marcado como failure.
        assert suite.failures == 0
        # tests = len(modulos) * (1 + len(archivos requeridos))
        expected = len(vc.REQUIRED_MODULES) * (1 + len(vc.REQUIRED_FILES_PER_MODULE))
        assert suite.tests == expected

    def test_returns_false_when_module_missing(self, sandbox):
        # Borrar uno de los modulos requeridos.
        target = vc.REQUIRED_MODULES[0]
        import shutil

        shutil.rmtree(sandbox / target)
        suite = vc.TestSuite("modules")
        assert vc.validate_course_structure(suite) is False
        # Debe haber al menos 1 fallo (el modulo borrado). Como el
        # script hace ``continue`` despues de detectar el modulo
        # ausente, no se agregan los cases de archivos requeridos
        # para ese modulo. Validamos que esa logica de continue
        # se comporte coherentemente.
        assert suite.failures >= 1

    def test_returns_false_when_required_file_missing(self, sandbox):
        target = sandbox / vc.REQUIRED_MODULES[0] / "README.md"
        target.unlink()
        suite = vc.TestSuite("modules")
        assert vc.validate_course_structure(suite) is False
        assert suite.failures == 1


class TestValidateRootFiles:
    def test_passes_in_full_sandbox(self, sandbox):
        suite = vc.TestSuite("root")
        assert vc.validate_root_files(suite) is True
        assert suite.failures == 0

    @pytest.mark.parametrize("missing", ["README.md", "package.json", ".gitignore"])
    def test_fails_when_any_root_file_missing(self, sandbox, missing):
        (sandbox / missing).unlink()
        suite = vc.TestSuite("root")
        assert vc.validate_root_files(suite) is False
        assert suite.failures == 1


class TestValidatePythonFiles:
    def test_passes_in_full_sandbox(self, sandbox):
        suite = vc.TestSuite("py")
        assert vc.validate_python_files(suite) is True
        assert suite.failures == 0

    def test_fails_when_init_module_missing(self, sandbox):
        (sandbox / "scripts/init_module.py").unlink()
        suite = vc.TestSuite("py")
        assert vc.validate_python_files(suite) is False
        assert suite.failures == 1


# ---------------------------------------------------------------------------
# CLI / main()
# ---------------------------------------------------------------------------
class TestMainCli:
    def test_validate_only_exits_zero_in_full_sandbox(
        self, sandbox, monkeypatch, capsys
    ):
        # ``main()`` llama ``sys.exit`` en modo --validate-only;
        # capturamos el SystemExit para asertar el codigo.
        monkeypatch.setattr("sys.argv", ["validate_course.py", "--validate-only"])
        with pytest.raises(SystemExit) as exc_info:
            vc.main()
        assert exc_info.value.code == 0
        # JUnit report debe haberse generado en cwd (sandbox).
        assert (sandbox / "validation-report.xml").exists()

    def test_validate_only_exits_nonzero_when_module_missing(
        self, sandbox, monkeypatch
    ):
        import shutil

        shutil.rmtree(sandbox / vc.REQUIRED_MODULES[0])
        monkeypatch.setattr("sys.argv", ["validate_course.py", "--validate-only"])
        with pytest.raises(SystemExit) as exc_info:
            vc.main()
        assert exc_info.value.code == 1

    def test_no_junit_flag_skips_report_generation(self, sandbox, monkeypatch):
        monkeypatch.setattr(
            "sys.argv",
            ["validate_course.py", "--validate-only", "--no-junit"],
        )
        with pytest.raises(SystemExit):
            vc.main()
        assert not (sandbox / "validation-report.xml").exists()

    def test_custom_junit_path_is_respected(self, sandbox, monkeypatch):
        custom = "custom-report.xml"
        monkeypatch.setattr(
            "sys.argv",
            ["validate_course.py", "--validate-only", "--junit-xml", custom],
        )
        with pytest.raises(SystemExit):
            vc.main()
        assert (sandbox / custom).exists()
        # Y el default no debe existir.
        assert not (sandbox / "validation-report.xml").exists()

    def test_full_mode_returns_true_in_full_sandbox(self, sandbox, monkeypatch):
        # Sin --validate-only ``main`` retorna en lugar de sys.exit.
        monkeypatch.setattr("sys.argv", ["validate_course.py"])
        result = vc.main()
        assert result is True
