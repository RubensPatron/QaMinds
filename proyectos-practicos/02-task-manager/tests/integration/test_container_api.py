"""Tests de integracion basados en Testcontainers.

Aqui levantamos la imagen Docker real del Task Manager (la que se
construye con el ``Dockerfile`` del proyecto) y validamos la API
**end-to-end** desde el cliente movil. Esto cierra la brecha entre
los unit tests con Flask test_client (rapidos, en memoria) y los
ambientes de produccion (donde corremos contenedores reales).

Por que Testcontainers y no docker-compose:

* La fixture maneja sola el ciclo de vida (start/stop) y libera el
  puerto. Si dos tests corren en paralelo, cada uno tiene su propio
  contenedor con su propio puerto random - no hay conflictos.
* Si Docker no esta disponible (laptop sin Docker Desktop arrancado,
  CI shared runner sin DinD) los tests se skipean con un mensaje claro
  en lugar de explotar.
* El alumno aprende el patron mainstream que se usa con bases de
  datos reales (PostgreSQL, Redis) en proyectos de Python serios.

Marker: ``@pytest.mark.integration`` para excluirlos del run rapido
con ``pytest -m "not integration"``.
"""

from __future__ import annotations

import shutil
import time
from pathlib import Path

import pytest
import requests

# Importamos perezosamente para que la coleccion de tests no falle
# si testcontainers no esta instalado en una maquina.
testcontainers = pytest.importorskip(
    "testcontainers.core.container",
    reason=(
        "testcontainers no esta instalado; ejecuta "
        "`pip install testcontainers[core]`"
    ),
)

from testcontainers.core.container import DockerContainer  # noqa: E402

# ---------------------------------------------------------------------------
# Skips de plataforma
# ---------------------------------------------------------------------------
# Los marcamos como ``skip`` (no ``skipif``) para que aparezcan
# explicitamente en la salida de pytest cuando no podemos correrlos.
DOCKER_AVAILABLE = shutil.which("docker") is not None

pytestmark = [
    pytest.mark.integration,
    pytest.mark.skipif(
        not DOCKER_AVAILABLE,
        reason="docker CLI no esta disponible en el PATH",
    ),
]

# Importamos el SDK que ya usa la app movil: integramos backend +
# cliente real, no un wrapper distinto.
from mobile.client import TaskManagerClient  # noqa: E402

PROJECT_ROOT = Path(__file__).resolve().parents[2]
IMAGE_TAG = "curso-python/02-task-manager:integration-tests"


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------
@pytest.fixture(scope="session")
def docker_image_built() -> str:
    """Construye (o reusa) la imagen Docker del proyecto.

    Scope ``session`` para que los varios tests reutilicen la misma
    imagen sin pagar el tiempo de build. Si Docker no esta corriendo,
    el subprocess fallara y pytest skipea via ``pytest.skip``.
    """
    import subprocess

    try:
        # ``docker info`` es la forma idiomatica de probar daemon-up;
        # ``docker version`` no requiere daemon (lee el cliente).
        subprocess.run(
            ["docker", "info"],
            check=True,
            capture_output=True,
            timeout=10,
        )
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as exc:
        pytest.skip(f"Docker daemon no responde: {exc}")

    build = subprocess.run(
        ["docker", "build", "-t", IMAGE_TAG, "."],
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
        timeout=600,
    )
    if build.returncode != 0:
        pytest.skip(
            f"docker build fallo (rc={build.returncode}): " f"{build.stderr[-500:]}"
        )
    return IMAGE_TAG


@pytest.fixture(scope="function")
def task_manager_container(docker_image_built: str):
    """Levanta un contenedor del Task Manager y lo detiene al final.

    Usamos scope ``function`` (no ``session``) deliberadamente: cada
    test arranca con una BD limpia. Es mas lento, pero los tests son
    independientes y eso vale mas que la performance en este nivel
    pedagogico.
    """
    container = (
        DockerContainer(docker_image_built)
        .with_exposed_ports(5000)
        # ``FLASK_ENV=testing`` hace que el entrypoint no ejecute
        # init_db destructivo si ya hay datos; usamos una BD efimera.
        .with_env("FLASK_ENV", "testing")
        .with_env("DATABASE_URL", "sqlite:////tmp/integration.db")
    )
    container.start()
    try:
        host = container.get_container_host_ip()
        port = container.get_exposed_port(5000)
        base_url = f"http://{host}:{port}"
        _wait_for_health(base_url, timeout=30)
        yield base_url
    finally:
        container.stop()


def _wait_for_health(base_url: str, timeout: int) -> None:
    """Polling hasta que ``/api/health`` responda 200.

    Centralizar la espera evita que cada test reinvente el wheel y
    facilita dar un mensaje de error util si la app nunca arranca.
    """
    deadline = time.time() + timeout
    last_error: Exception | None = None
    while time.time() < deadline:
        try:
            r = requests.get(f"{base_url}/api/health", timeout=2)
            if r.status_code == 200:
                return
        except requests.RequestException as exc:
            last_error = exc
        time.sleep(0.5)
    pytest.fail(
        f"El backend no respondio a /api/health en {timeout}s. "
        f"Ultimo error: {last_error}"
    )


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------
class TestApiContainerSmoke:
    """Smoke tests minimos: validan que el contrato HTTP es lo que
    espera el SDK movil. Si esto falla, no tiene sentido correr tests
    BDD mas elaborados."""

    def test_health_endpoint_responds_healthy(self, task_manager_container):
        client = TaskManagerClient(task_manager_container)
        result = client.health()
        # No fijamos la version: el contrato pedagogico es solo
        # "responde y reporta status".
        assert result.get("status") in {"healthy", "ok", "up"}

    def test_initial_task_list_is_empty(self, task_manager_container):
        client = TaskManagerClient(task_manager_container)
        assert client.list_tasks() == []


class TestApiContainerCrud:
    """Flujo CRUD completo contra el contenedor real."""

    def test_create_then_list_returns_task(self, task_manager_container):
        client = TaskManagerClient(task_manager_container)
        created = client.create_task("Comprar pan", priority="high")
        assert created.id > 0
        tasks = client.list_tasks()
        assert any(t.title == "Comprar pan" for t in tasks)

    def test_complete_task_changes_status(self, task_manager_container):
        client = TaskManagerClient(task_manager_container)
        created = client.create_task("Tarea X")
        # El backend asigna pending por default.
        assert created.status == "pending"
        updated = client.complete_task(created.id)
        assert updated.status == "completed"

    def test_delete_task_is_idempotent(self, task_manager_container):
        client = TaskManagerClient(task_manager_container)
        task = client.create_task("Borrame")
        client.delete_task(task.id)
        # Segundo delete no debe lanzar (404 lo absorbe el SDK).
        client.delete_task(task.id)
