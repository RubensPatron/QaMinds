"""Tests unitarios del SDK ``TaskManagerClient``.

Probamos contra un servidor falso simple basado en un
``requests.Session`` que enrutamos a una funcion local. No usamos
``responses`` ni ``requests-mock`` para no agregar dependencias
nuevas al curso.
"""

from __future__ import annotations

import json
from unittest.mock import MagicMock

import pytest
from mobile.client import Task, TaskManagerClient, TaskManagerClientError


def _fake_response(
    status_code: int = 200,
    payload=None,
    raise_exc: Exception = None,
):
    """Construye una respuesta falsa minimal para mockear Session.request."""
    if raise_exc is not None:
        # En este caso la sesion lanza directamente; no devolvemos response.
        raise raise_exc
    response = MagicMock()
    response.status_code = status_code
    if payload is None:
        response.content = b""
        response.json.side_effect = ValueError("no body")
        response.text = ""
    else:
        body = json.dumps(payload).encode()
        response.content = body
        response.json.return_value = payload
        response.text = body.decode()
    return response


@pytest.fixture
def session_mock():
    return MagicMock()


@pytest.fixture
def client(session_mock):
    return TaskManagerClient("http://backend.test", session=session_mock, timeout=2)


class TestUrlNormalization:
    def test_strips_trailing_slash_in_base_url(self):
        c = TaskManagerClient("http://x/")
        # Acceso a atributo: documentado en el dataclass.
        assert c.base_url == "http://x"

    def test_url_helper_prepends_slash_when_missing(self, client):
        # ``_url`` es interno pero el contrato esta documentado y
        # protege contra una clase de bug recurrente.
        assert client._url("api/health") == "http://backend.test/api/health"
        assert client._url("/api/health") == "http://backend.test/api/health"


class TestHealth:
    def test_health_returns_payload(self, client, session_mock):
        session_mock.request.return_value = _fake_response(
            200, {"status": "healthy", "version": "1.0"}
        )
        result = client.health()
        assert result == {"status": "healthy", "version": "1.0"}
        # Verificamos que paso por GET con la URL correcta.
        called_method, called_url = session_mock.request.call_args[0]
        assert called_method == "GET"
        assert called_url == "http://backend.test/api/health"


class TestListTasks:
    def test_returns_list_of_task_dataclasses(self, client, session_mock):
        session_mock.request.return_value = _fake_response(
            200,
            [
                {"id": 1, "title": "A", "priority": "high"},
                {"id": 2, "title": "B", "status": "completed"},
            ],
        )
        tasks = client.list_tasks()
        assert all(isinstance(t, Task) for t in tasks)
        assert tasks[0].title == "A"
        assert tasks[0].priority == "high"
        assert tasks[1].status == "completed"

    def test_accepts_dict_envelope(self, client, session_mock):
        # Algunas versiones del backend devuelven {"tasks": [...]}.
        session_mock.request.return_value = _fake_response(
            200, {"tasks": [{"id": 1, "title": "X"}]}
        )
        tasks = client.list_tasks()
        assert len(tasks) == 1
        assert tasks[0].id == 1

    def test_passes_filters_as_query_params(self, client, session_mock):
        session_mock.request.return_value = _fake_response(200, [])
        client.list_tasks(status="pending", priority="high", category_id=3)
        kwargs = session_mock.request.call_args.kwargs
        assert kwargs["params"] == {
            "status": "pending",
            "priority": "high",
            "category_id": 3,
        }


class TestCreateUpdateDelete:
    def test_create_task_sends_only_provided_fields(self, client, session_mock):
        session_mock.request.return_value = _fake_response(
            201,
            {"id": 7, "title": "New", "priority": "medium"},
        )
        task = client.create_task("New")
        assert task.id == 7
        kwargs = session_mock.request.call_args.kwargs
        assert kwargs["json"] == {
            "title": "New",
            "description": "",
            "priority": "medium",
        }

    def test_complete_task_uses_update_with_status(self, client, session_mock):
        session_mock.request.return_value = _fake_response(
            200, {"id": 1, "title": "X", "status": "completed"}
        )
        client.complete_task(1)
        kwargs = session_mock.request.call_args.kwargs
        assert kwargs["json"] == {"status": "completed"}

    def test_update_task_without_changes_raises(self, client):
        with pytest.raises(ValueError):
            client.update_task(1)

    def test_delete_task_swallows_404(self, client, session_mock):
        session_mock.request.return_value = _fake_response(404, {"error": "not found"})
        # No debe lanzar: la app movil considera la tarea ya borrada.
        client.delete_task(99)

    def test_delete_task_propagates_other_errors(self, client, session_mock):
        session_mock.request.return_value = _fake_response(500, {"error": "boom"})
        with pytest.raises(TaskManagerClientError) as exc_info:
            client.delete_task(99)
        assert exc_info.value.status_code == 500


class TestErrorHandling:
    def test_4xx_raises_with_status_code(self, client, session_mock):
        session_mock.request.return_value = _fake_response(
            400, {"error": "title required"}
        )
        with pytest.raises(TaskManagerClientError) as exc_info:
            client.create_task("")
        assert exc_info.value.status_code == 400
        assert "title required" in str(exc_info.value)

    def test_network_error_is_wrapped(self, client, session_mock):
        import requests as _requests

        session_mock.request.side_effect = _requests.ConnectionError("dns failure")
        with pytest.raises(TaskManagerClientError) as exc_info:
            client.health()
        # No exponemos la excepcion original a la UI; solo el mensaje.
        assert "dns failure" in str(exc_info.value)
        assert exc_info.value.status_code is None
