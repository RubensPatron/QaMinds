"""Driver falso compatible con el ``Protocol`` de Appium.

Permite correr tests UI en CI sin necesidad de Android SDK ni
servidor Appium real. Es decir, **es un test double**, no un mock
generico: simula el estado mutable de la pantalla (titulos visibles,
inputs, etc.) y aplica las interacciones (click, send_keys) sobre ese
estado.

Uso pedagogico:

* En CI rapido (``test:bdd``) inyectamos esta clase para validar la
  logica de los page objects y los step definitions.
* En CI nightly o local con Android, el alumno cambia una sola linea
  para usar ``appium.webdriver.Remote(...)``. Los tests no cambian.

Esto encarna el principio de "test pyramid": las pruebas que no
necesitan UI real corren rapidas y deterministicamente; las pruebas
end-to-end con Appium real se reservan para una fase posterior.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class FakeElement:
    """Representa un elemento visible en la pantalla actual.

    Los page objects llaman ``element.click()``, ``send_keys(...)`` y
    ``element.text``; este test double cubre exactamente esas tres
    operaciones - no agregamos mas API para no esconder bugs.
    """

    locator_id: str
    text: str = ""
    on_click: Optional[callable] = None  # type: ignore[type-arg]

    def click(self) -> None:
        if self.on_click is not None:
            self.on_click()

    def send_keys(self, value: str) -> None:
        # Concatenamos para imitar el comportamiento real de Android
        # cuando no se hace clear() previo.
        self.text = (self.text or "") + value

    def clear(self) -> None:
        self.text = ""


@dataclass
class _ScreenState:
    """Estado mutable de la pantalla simulada.

    Lo que queremos modelar:
    - tareas visibles (titulos)
    - campos del formulario crear-tarea
    - que pantalla esta activa (lista vs crear)
    """

    visible_screen: str = "list"  # "list" | "create"
    task_titles: list[str] = field(default_factory=list)
    create_form: dict[str, str] = field(default_factory=dict)


class FakeAppiumDriver:
    """Driver double que satisface ``WebDriverLike``."""

    def __init__(self, initial_titles: Optional[list[str]] = None) -> None:
        self.state = _ScreenState(task_titles=list(initial_titles or []))
        self._closed = False

    # ----- API que usan los page objects ---------------------------
    def find_element(self, by: str, value: str) -> FakeElement:
        elements = self.find_elements(by, value)
        if not elements:
            # Imitamos el ``NoSuchElementException`` de Selenium con
            # un error explicito: que el test falle con contexto util.
            raise LookupError(f"No element matched ({by}={value!r})")
        return elements[0]

    def find_elements(self, by: str, value: str) -> list[FakeElement]:
        # Nota: en Appium real ``by`` es un string ("id", "xpath",
        # etc.); aqui ignoramos ``by`` porque solo usamos un namespace
        # plano de IDs - el alumno puede extender esto si lo necesita.
        if self.state.visible_screen == "list":
            return self._find_in_list(value)
        if self.state.visible_screen == "create":
            return self._find_in_create_form(value)
        return []

    def quit(self) -> None:
        self._closed = True

    # ----- helpers internos -----------------------------------------
    def _find_in_list(self, value: str) -> list[FakeElement]:
        if value == "com.taskmanager:id/task_list":
            return [FakeElement(value)]
        if value == "com.taskmanager:id/empty_state":
            return [FakeElement(value)] if not self.state.task_titles else []
        if value == "com.taskmanager:id/task_row_title":
            return [FakeElement(value, text=title) for title in self.state.task_titles]
        if value == "com.taskmanager:id/btn_create_task":
            # El click cambia la pantalla activa.
            def _go_to_create() -> None:
                self.state.visible_screen = "create"
                self.state.create_form = {}

            return [FakeElement(value, on_click=_go_to_create)]
        return []

    def _find_in_create_form(self, value: str) -> list[FakeElement]:
        # Para los inputs guardamos el texto en ``create_form`` via
        # un wrapper que expone los mismos send_keys/clear pero los
        # persiste en el dict del estado.
        field_map = {
            "com.taskmanager:id/input_title": "title",
            "com.taskmanager:id/input_description": "description",
        }
        if value in field_map:
            key = field_map[value]
            return [_FormFieldElement(self.state, key)]
        if value == "com.taskmanager:id/select_priority":
            # El click no hace nada por si solo; la seleccion se
            # consolida con el accessibility_id (low/medium/high).
            return [FakeElement(value)]
        if value in ("low", "medium", "high"):

            def _set_priority(p: str = value) -> None:
                self.state.create_form["priority"] = p

            return [FakeElement(value, on_click=_set_priority)]
        if value == "com.taskmanager:id/btn_save":

            def _save() -> None:
                title = self.state.create_form.get("title", "")
                if title:
                    self.state.task_titles.append(title)
                self.state.visible_screen = "list"

            return [FakeElement(value, on_click=_save)]
        if value == "com.taskmanager:id/btn_cancel":

            def _cancel() -> None:
                self.state.visible_screen = "list"

            return [FakeElement(value, on_click=_cancel)]
        return []


class _FormFieldElement:
    """Elemento de formulario cuyo texto vive en el dict del estado.

    No hereda de ``FakeElement`` (que es dataclass) para evitar
    chocar con el setter generado para el campo ``text``: aqui ``text``
    es una propiedad de solo lectura, y la escritura va contra el
    estado compartido via ``send_keys``/``clear``. Cumple el mismo
    contrato que ``FakeElement`` desde el punto de vista de los page
    objects (click, send_keys, clear, text), que es lo que importa.
    """

    def __init__(self, state: _ScreenState, key: str) -> None:
        self._state = state
        self._key = key
        self.locator_id = key
        # Sin handler de click: los inputs no reaccionan a click()
        # en este modelo simplificado (la app real abriria teclado).
        self.on_click = None

    @property
    def text(self) -> str:
        return self._state.create_form.get(self._key, "")

    def click(self) -> None:
        # No-op: enfocar un input no cambia estado relevante para tests.
        return None

    def send_keys(self, value: str) -> None:
        current = self._state.create_form.get(self._key, "")
        self._state.create_form[self._key] = current + value

    def clear(self) -> None:
        self._state.create_form[self._key] = ""
