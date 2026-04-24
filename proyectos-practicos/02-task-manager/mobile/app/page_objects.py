"""Page Objects para la app movil del Task Manager.

Este modulo define la abstraccion de pantallas (page objects) que
usan los tests UI con Appium. Esta separacion es importante por dos
motivos:

* **Tests legibles**: los step definitions BDD hablan de
  ``screen.tap_create_task()`` en vez de ``driver.find_element(By.ID,
  "btn_create").click()``. Eso es exactamente lo que se ensena en el
  Modulo 7 (Appium Mobile Testing).
* **CI sin emulador**: los page objects reciben un ``driver`` por
  inyeccion. En CI rapido pasamos un *fake driver* (ver el modulo
  ``fake_driver``); en CI nightly o local con Android conectamos un
  ``appium.webdriver.Remote`` real. Los tests son los mismos.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Protocol


class WebDriverLike(Protocol):
    """Subset minimo de la API de Appium WebDriver que usamos.

    Definir un Protocol explicito hace que sea trivial crear un
    *fake driver* en tests sin instalar selenium completo.
    """

    def find_element(self, by: str, value: str) -> Any: ...  # noqa: E704

    def find_elements(self, by: str, value: str) -> list[Any]: ...  # noqa: E704

    def quit(self) -> None: ...  # noqa: E704


# Locators centralizados. En un proyecto real estarian en un YAML
# generado a partir de los IDs de Android; aqui los dejamos en codigo
# para que el alumno vea el patron sin overhead de configuracion.
@dataclass(frozen=True)
class Locator:
    by: str
    value: str


# El curso usa "id" como string para que los tests no dependan de
# selenium estando instalado durante import time.
ID = "id"
ACCESSIBILITY_ID = "accessibility id"
XPATH = "xpath"


class TaskListScreen:
    """Pantalla principal: lista de tareas + boton de crear."""

    # IDs siguen la convencion Android: ``com.taskmanager:id/...``.
    LIST_VIEW = Locator(ID, "com.taskmanager:id/task_list")
    EMPTY_STATE = Locator(ID, "com.taskmanager:id/empty_state")
    BTN_CREATE = Locator(ID, "com.taskmanager:id/btn_create_task")
    TASK_ROW_TITLE = Locator(ID, "com.taskmanager:id/task_row_title")

    def __init__(self, driver: WebDriverLike) -> None:
        self.driver = driver

    def is_displayed(self) -> bool:
        """Verifica que la pantalla este visible. Lo usamos como
        ``Given`` en los escenarios BDD."""
        # find_elements (en plural) devuelve [] si no encuentra, lo
        # que evita una excepcion y es el patron recomendado por
        # SeleniumHQ para "is displayed?".
        return bool(self.driver.find_elements(self.LIST_VIEW.by, self.LIST_VIEW.value))

    def task_titles(self) -> list[str]:
        """Lee los titulos de las filas visibles."""
        rows = self.driver.find_elements(
            self.TASK_ROW_TITLE.by, self.TASK_ROW_TITLE.value
        )
        # ``rows`` puede contener WebElement reales o stubs con
        # atributo ``text``; en ambos casos extraemos el texto.
        return [row.text for row in rows]

    def is_empty(self) -> bool:
        """Si la API no devolvio tareas, la app muestra un empty state."""
        return bool(
            self.driver.find_elements(self.EMPTY_STATE.by, self.EMPTY_STATE.value)
        )

    def tap_create_task(self) -> "CreateTaskScreen":
        """Abre el formulario de crear tarea."""
        self.driver.find_element(self.BTN_CREATE.by, self.BTN_CREATE.value).click()
        return CreateTaskScreen(self.driver)


class CreateTaskScreen:
    """Formulario de creacion de tarea."""

    INPUT_TITLE = Locator(ID, "com.taskmanager:id/input_title")
    INPUT_DESCRIPTION = Locator(ID, "com.taskmanager:id/input_description")
    SELECT_PRIORITY = Locator(ID, "com.taskmanager:id/select_priority")
    BTN_SAVE = Locator(ID, "com.taskmanager:id/btn_save")
    BTN_CANCEL = Locator(ID, "com.taskmanager:id/btn_cancel")

    def __init__(self, driver: WebDriverLike) -> None:
        self.driver = driver

    def fill_title(self, text: str) -> "CreateTaskScreen":
        # Devolver self habilita el patron fluent: muy util en BDD
        # cuando un step encadena varias acciones.
        elem = self.driver.find_element(self.INPUT_TITLE.by, self.INPUT_TITLE.value)
        elem.clear()
        elem.send_keys(text)
        return self

    def fill_description(self, text: str) -> "CreateTaskScreen":
        elem = self.driver.find_element(
            self.INPUT_DESCRIPTION.by, self.INPUT_DESCRIPTION.value
        )
        elem.clear()
        elem.send_keys(text)
        return self

    def select_priority(self, priority: str) -> "CreateTaskScreen":
        # Validamos en cliente para que un typo del test falle aqui
        # con un mensaje claro y no contra el backend con un 400.
        valid = {"low", "medium", "high"}
        if priority not in valid:
            raise ValueError(f"priority must be one of {valid}, got {priority!r}")
        self.driver.find_element(
            self.SELECT_PRIORITY.by, self.SELECT_PRIORITY.value
        ).click()
        # El menu desplegable usa accessibility_id == priority.
        self.driver.find_element(ACCESSIBILITY_ID, priority).click()
        return self

    def tap_save(self) -> TaskListScreen:
        """Guarda y vuelve a la lista."""
        self.driver.find_element(self.BTN_SAVE.by, self.BTN_SAVE.value).click()
        return TaskListScreen(self.driver)

    def tap_cancel(self) -> TaskListScreen:
        self.driver.find_element(self.BTN_CANCEL.by, self.BTN_CANCEL.value).click()
        return TaskListScreen(self.driver)
