# Task Manager Mobile - capa cliente

Esta carpeta agrupa todo el código que vive del lado del **cliente
móvil** del proyecto: el SDK que consume la API REST y los *page
objects* que abstraen las pantallas para los tests UI.

## Estructura

```text
mobile/
├── __init__.py
├── client/                 # SDK Python para la API REST
│   ├── __init__.py
│   └── api_client.py       # TaskManagerClient + dataclass Task
└── app/                    # Capa "app móvil"
    ├── __init__.py
    ├── page_objects.py     # TaskListScreen, CreateTaskScreen
    └── fake_driver.py      # FakeAppiumDriver (test double)
```

## Filosofía

El proyecto del curso **no requiere instalar Android Studio ni tener
un emulador corriendo** para ejecutar los tests móviles. En su lugar:

1. Los *page objects* (`mobile/app/page_objects.py`) están escritos
   contra un `Protocol` mínimo (`WebDriverLike`) que cualquier driver
   tipo Selenium/Appium satisface.
2. El `FakeAppiumDriver` simula el estado de la pantalla en memoria
   y aplica clicks/sendkeys sobre ese estado. Es suficiente para
   probar la lógica de los page objects y los step definitions BDD.
3. Cuando el alumno quiera correr los **mismos tests** contra un
   emulador real, sólo cambia la fixture: usa
   `appium.webdriver.Remote(...)` en lugar de `FakeAppiumDriver()`.

Esto sigue el principio de la **pirámide de tests**: las pruebas
rápidas (unit + page-object con driver fake) son la base; las pruebas
end-to-end con Appium real se reservan para CI nightly y validación
manual.

## Cómo usar el SDK desde la app móvil

```python
from mobile.client import TaskManagerClient

client = TaskManagerClient("http://10.0.2.2:5000")  # 10.0.2.2 = host desde emulador

# Listar tareas con filtros
tasks = client.list_tasks(status="pending", priority="high")

# Crear, completar, borrar
new_task = client.create_task("Pagar internet", priority="high")
client.complete_task(new_task.id)
client.delete_task(new_task.id)  # idempotente: no falla si ya no existe
```

El SDK envuelve todos los errores HTTP / red en
`TaskManagerClientError`, así la UI puede hacer un único `except` sin
acoplarse a `requests`.

## Cómo correr los tests

```bash
# Unit tests (rapido, sin Docker ni Android)
python -m pytest tests/mobile

# Tests BDD de la app movil (FakeAppiumDriver)
behave features/mobile -t @mobile

# Tests de integracion con contenedor real (requiere Docker)
python -m pytest tests/integration -m integration
```
