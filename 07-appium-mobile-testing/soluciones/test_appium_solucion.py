"""Solución de referencia: test Appium + pytest (Módulo 07).

Requisitos previos (no es parte del código):
- Appium 2.x corriendo en http://127.0.0.1:4723
- Driver uiautomator2 instalado: ``appium driver install uiautomator2``
- Un emulador/device Android conectado: ``adb devices`` debe listarlo
- App de prueba instalable (APK) o app ya instalada en el device.

Ejecutar:
    pip install appium-python-client pytest
    pytest test_appium_solucion.py -v

Si no hay Appium corriendo, los tests se auto-saltan (fixture ``driver``
hace ``pytest.skip``). Esto es a propósito: el archivo vive en CI sin
romper el pipeline.
"""

from __future__ import annotations

import os
from typing import Iterator

import pytest

try:
    from appium import webdriver  # type: ignore[import-not-found]
    from appium.options.android import (
        UiAutomator2Options,  # type: ignore[import-not-found]
    )
    from selenium.webdriver.common.by import By  # type: ignore[import-not-found]
except ImportError:  # pragma: no cover
    webdriver = None  # type: ignore[assignment]
    UiAutomator2Options = None  # type: ignore[assignment]
    By = None  # type: ignore[assignment]


APPIUM_URL = os.environ.get("APPIUM_URL", "http://127.0.0.1:4723")


def _opciones_android() -> object:
    """Capabilities mínimas para uiautomator2 contra el emulador default."""
    opts = UiAutomator2Options()
    opts.platform_name = "Android"
    opts.device_name = os.environ.get("ANDROID_DEVICE", "emulator-5554")
    opts.app_package = os.environ.get("APP_PACKAGE", "com.android.settings")
    opts.app_activity = os.environ.get("APP_ACTIVITY", ".Settings")
    opts.no_reset = True
    opts.new_command_timeout = 60
    return opts


@pytest.fixture(scope="session")
def driver() -> Iterator[object]:
    """Conecta a Appium; si no hay server o driver, skip."""
    if webdriver is None:
        pytest.skip("appium-python-client no instalado")
    try:
        drv = webdriver.Remote(APPIUM_URL, options=_opciones_android())
    except Exception as exc:  # noqa: BLE001
        pytest.skip(f"Appium no disponible: {exc}")
    try:
        yield drv
    finally:
        drv.quit()


def test_app_se_abre(driver: object) -> None:
    """Smoke test: la app se abrió y el driver responde."""
    current_package = driver.current_package  # type: ignore[attr-defined]
    assert current_package, "driver no reporta paquete actual"


def test_encuentra_elemento_raiz(driver: object) -> None:
    """Hay al menos un elemento renderizado."""
    root = driver.find_element(By.XPATH, "//*")  # type: ignore[attr-defined]
    assert root is not None


def test_screenshot_generado(driver: object, tmp_path) -> None:  # type: ignore[no-untyped-def]
    """Podemos capturar pantalla (debugging visual)."""
    salida = tmp_path / "screen.png"
    ok = driver.save_screenshot(str(salida))  # type: ignore[attr-defined]
    assert ok and salida.exists() and salida.stat().st_size > 0
