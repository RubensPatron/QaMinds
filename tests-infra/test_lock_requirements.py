"""Tests para ``scripts.lock_requirements``.

Validan la logica del script de lock sin invocar pip-compile real
(eso seria lento y dependiente de la red). Mockeamos
``subprocess.run`` para simular los distintos escenarios.
"""

from __future__ import annotations

import sys
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import lock_requirements as lr  # noqa: E402


@pytest.fixture
def fake_targets(tmp_path: Path, monkeypatch):
    """Sustituye ``TARGETS`` por un set en tmp_path con .in pre-creado."""
    folder = tmp_path / "p"
    folder.mkdir()
    in_file = folder / "requirements.in"
    in_file.write_text("requests>=2.0\n", encoding="utf-8")
    monkeypatch.setattr(
        lr,
        "TARGETS",
        {"demo": (folder, "requirements.in", "requirements.txt")},
    )
    return folder


class TestLockTarget:
    def test_lock_writes_output_when_pip_compile_succeeds(
        self, fake_targets, monkeypatch
    ):
        out = fake_targets / "requirements.txt"

        # Simulamos que pip-compile escribe el output. La firma de
        # ``subprocess.run`` admite cwd, capture_output, etc.; usamos
        # un side_effect que cree el fichero esperado.
        def fake_run(cmd, *args, **kwargs):
            # ``--output-file=...`` es el 5to elemento (indices: 0
            # pip-compile, 1 --quiet, 2 --strip-extras, 3 --resolver,
            # 4 --output-file=PATH).
            for token in cmd:
                if isinstance(token, str) and token.startswith("--output-file="):
                    out_path = Path(token.split("=", 1)[1])
                    out_path.write_text(
                        "# header line 1\n# header line 2\n# header line 3\n"
                        "# header line 4\n# header line 5\n# header line 6\n"
                        "requests==2.31.0\n",
                        encoding="utf-8",
                    )
            return type("R", (), {"returncode": 0, "stderr": "", "stdout": ""})()

        monkeypatch.setattr(lr.subprocess, "run", fake_run)
        assert lr.lock_target("demo") is True
        assert out.exists()
        assert "requests==2.31.0" in out.read_text(encoding="utf-8")

    def test_lock_returns_false_when_pip_compile_fails(self, fake_targets, monkeypatch):
        def fake_run(cmd, *args, **kwargs):
            return type("R", (), {"returncode": 1, "stderr": "boom", "stdout": ""})()

        monkeypatch.setattr(lr.subprocess, "run", fake_run)
        assert lr.lock_target("demo") is False

    def test_skip_when_in_file_missing(self, fake_targets, capsys):
        (fake_targets / "requirements.in").unlink()
        assert lr.lock_target("demo") is True
        captured = capsys.readouterr()
        assert "[SKIP]" in captured.out


class TestCheckMode:
    def test_check_passes_when_files_match(self, fake_targets, monkeypatch):
        # Pre-creamos el lockfile con el mismo contenido que devuelve
        # el "fake pip-compile". Despues de strip-header (6 lineas),
        # ambos coinciden.
        out = fake_targets / "requirements.txt"
        out.write_text(
            "# h1\n# h2\n# h3\n# h4\n# h5\n# h6\nrequests==2.31.0\n",
            encoding="utf-8",
        )

        def fake_run(cmd, *args, **kwargs):
            is_dry = "--dry-run" in cmd
            for token in cmd:
                if isinstance(token, str) and token.startswith("--output-file="):
                    if is_dry:
                        continue
                    Path(token.split("=", 1)[1]).write_text(
                        "# x1\n# x2\n# x3\n# x4\n# x5\n# x6\nrequests==2.31.0\n",
                        encoding="utf-8",
                    )
            return type("R", (), {"returncode": 0, "stderr": "", "stdout": ""})()

        monkeypatch.setattr(lr.subprocess, "run", fake_run)
        assert lr.lock_target("demo", check=True) is True

    def test_check_fails_on_drift(self, fake_targets, monkeypatch, capsys):
        out = fake_targets / "requirements.txt"
        out.write_text(
            "# h1\n# h2\n# h3\n# h4\n# h5\n# h6\nrequests==2.30.0\n",
            encoding="utf-8",
        )

        def fake_run(cmd, *args, **kwargs):
            # Si pip-compile corre con --dry-run no debe escribir el
            # output (es lo que hace pip-compile real). Solo escribe
            # cuando es la regeneracion al tmp en _check_no_drift.
            is_dry = "--dry-run" in cmd
            for token in cmd:
                if isinstance(token, str) and token.startswith("--output-file="):
                    if is_dry:
                        continue
                    Path(token.split("=", 1)[1]).write_text(
                        "# x1\n# x2\n# x3\n# x4\n# x5\n# x6\nrequests==2.31.0\n",
                        encoding="utf-8",
                    )
            return type("R", (), {"returncode": 0, "stderr": "", "stdout": ""})()

        monkeypatch.setattr(lr.subprocess, "run", fake_run)
        assert lr.lock_target("demo", check=True) is False
        out_text = capsys.readouterr().out
        assert "[DRIFT]" in out_text

    def test_check_fails_when_lockfile_missing(self, fake_targets, capsys):
        # Nunca creamos requirements.txt para este test.
        assert lr.lock_target("demo", check=True) is False
        assert "lockfile" in capsys.readouterr().out


class TestStripHeader:
    def test_strips_first_six_lines(self):
        text = "\n".join(f"line{i}" for i in range(10))
        out = lr._strip_header(text)
        assert out.startswith("line6")
        assert "line0" not in out


class TestMain:
    def test_main_returns_2_when_pip_compile_unavailable(self, monkeypatch):
        monkeypatch.setattr(lr, "_have_pip_compile", lambda: False)
        assert lr.main([]) == 2

    def test_main_returns_0_on_success(self, fake_targets, monkeypatch):
        monkeypatch.setattr(lr, "_have_pip_compile", lambda: True)
        monkeypatch.setattr(lr, "lock_target", lambda label, check=False: True)
        assert lr.main(["demo"]) == 0

    def test_main_returns_1_on_failure(self, fake_targets, monkeypatch):
        monkeypatch.setattr(lr, "_have_pip_compile", lambda: True)
        monkeypatch.setattr(lr, "lock_target", lambda label, check=False: False)
        assert lr.main(["demo"]) == 1
