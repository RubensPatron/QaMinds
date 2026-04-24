"""Step definitions para los escenarios mobile (BDD).

Estos pasos NO arrancan un emulador Android real. En su lugar usan
``FakeAppiumDriver`` para que los tests corran rapido y sin
dependencias externas. Los page objects son los mismos que se usaran
con Appium real - solo cambia el driver subyacente.

Cuando se quiera correr contra Android real:

1. Crear ``features/mobile/environment.py`` que en ``before_all``
   construya un ``appium.webdriver.Remote(...)``.
2. En ese mismo hook, hacer ``context.driver = remote_driver``.
3. Comentar/saltar la fixture local ``_ensure_fake_driver`` de aqui.
"""

from __future__ import annotations

import sys
from pathlib import Path

from behave import given, then, when

# Hacemos que ``mobile/`` sea importable cuando behave corre desde
# el root del proyecto (que es lo habitual en CI).
project_root = Path(__file__).resolve().parent.parent.parent
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

from mobile.app import (  # noqa: E402  - import after sys.path mutation
    FakeAppiumDriver,
    TaskListScreen,
)


def _ensure_fake_driver(context, initial_titles=None):
    """Crea (o re-crea) un driver fake en ``context.driver``.

    Lo hacemos lazy en cada Given para que cada escenario empiece
    con un dispositivo limpio. Si en el futuro se quiere correr
    contra Appium real, basta con que ``environment.before_scenario``
    setee ``context.driver`` y omita esta llamada.
    """
    context.driver = FakeAppiumDriver(initial_titles=initial_titles or [])
    # No abrimos pantalla aqui: el step "abro la app" se encarga.
    context.task_list_screen = None
    context.create_screen = None
    context.last_error = None


# -----------------------------------------------------------------
# Givens
# -----------------------------------------------------------------
@given("el dispositivo movil arranca sin tareas locales")
def step_device_starts_empty(context):
    _ensure_fake_driver(context, initial_titles=[])


@given("el dispositivo movil arranca con las siguientes tareas locales")
@given("el dispositivo movil arranca con las siguientes tareas locales:")
def step_device_starts_with_tasks(context):
    titles = [row["titulo"] for row in context.table]
    _ensure_fake_driver(context, initial_titles=titles)


# -----------------------------------------------------------------
# Whens
# -----------------------------------------------------------------
@when("abro la app de Task Manager")
@given("abro la app de Task Manager")
def step_open_app(context):
    # En el fake driver "abrir la app" es solo instanciar el page
    # object; en Appium real seria ``driver.activate_app(...)``.
    context.task_list_screen = TaskListScreen(context.driver)


@when('toco el boton "crear tarea"')
def step_tap_create(context):
    context.create_screen = context.task_list_screen.tap_create_task()


@when('escribo "{text}" en el campo titulo')
def step_fill_title(context, text):
    context.create_screen.fill_title(text)


@when('escribo "{text}" en el campo descripcion')
def step_fill_description(context, text):
    context.create_screen.fill_description(text)


@when('selecciono prioridad "{priority}"')
def step_select_priority(context, priority):
    context.create_screen.select_priority(priority)


@when('intento seleccionar prioridad "{priority}"')
def step_try_select_invalid_priority(context, priority):
    # Capturamos la excepcion para que el escenario pueda asertar
    # que la app rechaza la entrada sin crashear el test.
    try:
        context.create_screen.select_priority(priority)
    except ValueError as exc:
        context.last_error = exc


@when("toco guardar")
def step_tap_save(context):
    context.task_list_screen = context.create_screen.tap_save()


@when("toco cancelar")
def step_tap_cancel(context):
    context.task_list_screen = context.create_screen.tap_cancel()


# -----------------------------------------------------------------
# Thens
# -----------------------------------------------------------------
@then("veo la pantalla de lista de tareas")
def step_see_list_screen(context):
    # Si veniamos del formulario, ``task_list_screen`` ya fue
    # reemplazado por el page object devuelto por save/cancel.
    if context.task_list_screen is None:
        context.task_list_screen = TaskListScreen(context.driver)
    assert context.task_list_screen.is_displayed(), "se esperaba TaskListScreen visible"


@then("veo un empty state indicando que no hay tareas")
def step_see_empty_state(context):
    assert (
        context.task_list_screen.is_empty()
    ), "se esperaba empty state pero hay tareas visibles"


@then("la lista muestra {count:d} tareas")
def step_list_count(context, count):
    titles = context.task_list_screen.task_titles()
    assert (
        len(titles) == count
    ), f"se esperaban {count} tareas, hay {len(titles)}: {titles}"


@then('la lista contiene la tarea "{title}"')
def step_list_contains(context, title):
    titles = context.task_list_screen.task_titles()
    assert title in titles, f'tarea "{title}" no esta en {titles}'


@then('la lista no contiene la tarea "{title}"')
def step_list_not_contains(context, title):
    titles = context.task_list_screen.task_titles()
    assert title not in titles, f'tarea "{title}" no deberia estar en {titles}'


@then("la app rechaza la prioridad invalida")
def step_invalid_priority_rejected(context):
    assert isinstance(
        context.last_error, ValueError
    ), f"se esperaba ValueError, hubo {context.last_error!r}"
