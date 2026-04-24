"""Tests unitarios para los page objects con FakeAppiumDriver.

Validan la **interaccion entre page objects y driver**, no la API de
backend (eso lo cubren los tests del SDK por separado). Si estos
tests pasan, los step definitions BDD tambien pasaran porque comparten
la misma cadena page-object -> driver.
"""

from __future__ import annotations

import pytest
from mobile.app import CreateTaskScreen, FakeAppiumDriver, TaskListScreen


@pytest.fixture
def empty_driver() -> FakeAppiumDriver:
    """Driver con dispositivo recien arrancado, sin tareas."""
    return FakeAppiumDriver(initial_titles=[])


@pytest.fixture
def driver_with_tasks() -> FakeAppiumDriver:
    """Driver con tres tareas precargadas (reutilizable en varios tests)."""
    return FakeAppiumDriver(
        initial_titles=["Comprar cafe", "Escribir reporte", "Ir al gym"]
    )


class TestTaskListScreen:
    def test_displayed_immediately_after_app_open(self, empty_driver):
        # La lista se considera "displayed" mientras el driver siga
        # en la pantalla "list". Esto es lo que valida ``Given abro
        # la app`` en BDD.
        screen = TaskListScreen(empty_driver)
        assert screen.is_displayed() is True

    def test_empty_state_when_no_tasks(self, empty_driver):
        screen = TaskListScreen(empty_driver)
        assert screen.is_empty() is True
        assert screen.task_titles() == []

    def test_lists_existing_tasks(self, driver_with_tasks):
        screen = TaskListScreen(driver_with_tasks)
        assert screen.is_empty() is False
        assert screen.task_titles() == [
            "Comprar cafe",
            "Escribir reporte",
            "Ir al gym",
        ]


class TestCreateTaskScreen:
    def test_filling_form_and_saving_adds_task_to_list(self, empty_driver):
        list_screen = TaskListScreen(empty_driver)
        create_screen = list_screen.tap_create_task()
        list_screen_after = (
            create_screen.fill_title("Pagar internet")
            .fill_description("vence el 30")
            .select_priority("high")
            .tap_save()
        )
        assert list_screen_after.task_titles() == ["Pagar internet"]

    def test_cancel_does_not_add_task(self, empty_driver):
        list_screen = TaskListScreen(empty_driver)
        create_screen = list_screen.tap_create_task()
        create_screen.fill_title("No deberia guardarse")
        list_screen_after = create_screen.tap_cancel()
        assert list_screen_after.task_titles() == []

    @pytest.mark.parametrize("invalid", ["urgentisima", "", "HIGH", "1"])
    def test_invalid_priority_raises_value_error(self, empty_driver, invalid):
        list_screen = TaskListScreen(empty_driver)
        create_screen = list_screen.tap_create_task()
        with pytest.raises(ValueError):
            create_screen.select_priority(invalid)

    def test_save_returns_to_task_list(self, empty_driver):
        list_screen = TaskListScreen(empty_driver)
        create_screen = list_screen.tap_create_task()
        result = create_screen.fill_title("X").tap_save()
        # Verificamos el tipo, no solo que sea truthy: el contrato
        # del page object es "regreso a TaskListScreen".
        assert isinstance(result, TaskListScreen)
        assert result.is_displayed()
