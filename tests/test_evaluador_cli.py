"""Tests de la CLI (`python -m evaluador`): argumentos y códigos de salida."""

from __future__ import annotations

from pathlib import Path

import pytest

from evaluador import __main__ as cli


@pytest.fixture
def repo_fake(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Crea un 'curso-python' ficticio con módulos y apunta root_dir a él."""
    # Apuntar root_dir del CLI al directorio temporal.
    monkeypatch.setattr(cli, "root_dir", lambda: tmp_path)
    return tmp_path


def _crear_modulo(base: Path, nombre: str, *, fallo: bool = False) -> None:
    mod = base / nombre
    mod.mkdir()
    if fallo:
        contenido = """
from evaluador import Check

def _falla():
    assert False, "forzado"

CHECKS = [Check(id='f', title='falla', fn=_falla)]
"""
    else:
        contenido = """
from evaluador import Check

CHECKS = [Check(id='ok', title='ok', fn=lambda: None)]
"""
    (mod / "checks.py").write_text(contenido, encoding="utf-8")


class TestMain:
    def test_sin_modulos_retorna_1(self, repo_fake: Path, capsys) -> None:
        codigo = cli.main([])
        assert codigo == 1
        assert "No se encontraron" in capsys.readouterr().out

    def test_todo_pasa_retorna_0(self, repo_fake: Path) -> None:
        _crear_modulo(repo_fake, "01-python-basico")
        assert cli.main(["--quiet"]) == 0

    def test_strict_con_fallo_retorna_2(self, repo_fake: Path) -> None:
        _crear_modulo(repo_fake, "01-python-basico", fallo=True)
        assert cli.main(["--quiet", "--strict"]) == 2

    def test_sin_strict_con_fallo_retorna_0(self, repo_fake: Path) -> None:
        _crear_modulo(repo_fake, "01-python-basico", fallo=True)
        # Sin --strict, el código de salida es 0 aunque haya fallos.
        assert cli.main(["--quiet"]) == 0

    def test_json_escribe_archivo(self, repo_fake: Path, tmp_path: Path) -> None:
        _crear_modulo(repo_fake, "01-python-basico")
        destino = tmp_path / "progreso.json"
        codigo = cli.main(["--quiet", "--json-path", str(destino)])
        assert codigo == 0
        assert destino.exists()
        import json

        data = json.loads(destino.read_text(encoding="utf-8"))
        assert "summary" in data and "modules" in data

    def test_filtrar_por_modulo_especifico(self, repo_fake: Path) -> None:
        _crear_modulo(repo_fake, "01-python-basico")
        _crear_modulo(repo_fake, "03-pip-y-paquetes", fallo=True)
        # Pasando solo el que pasa, --strict no debe fallar.
        assert cli.main(["01-python-basico", "--quiet", "--strict"]) == 0

    def test_modulo_sin_checks_py_se_omite(self, repo_fake: Path, capsys) -> None:
        # Sin checks.py en ningún módulo, pero pedimos uno por nombre.
        codigo = cli.main(["01-python-basico"])
        out = capsys.readouterr().out
        # Al no tener checks.py, se omite y sigue sin módulos evaluados.
        assert "no tiene checks.py" in out
        assert codigo == 0 or codigo == 1  # depende de si hubo reportes
