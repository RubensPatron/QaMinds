"""SDK Python para el backend Task Manager.

Este modulo es el unico punto de entrada que la aplicacion movil usa
para hablar con la API REST. Centralizar las llamadas aqui tiene tres
beneficios pedagogicos importantes:

1. La app movil no conoce ``requests`` ni URLs - solo metodos de alto
   nivel como ``client.list_tasks()``. Esto es exactamente la
   "Interface Segregation" del SOLID aplicada al limite mobile/back.
2. Los tests pueden inyectar una instancia con ``base_url`` apuntando
   a un Flask test_client o a un Testcontainer (ver tests/integration).
3. Cuando la API cambia, solo hay que tocar este archivo, no las
   pantallas ni los step definitions BDD.

El SDK NO maneja autenticacion compleja porque el backend del curso
no implementa OAuth todavia; cuando se agregue, este es el lugar
correcto para inyectar el header ``Authorization``.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional

import requests

# Timeout por defecto generoso (mobile suele tener latencia variable)
# pero acotado para que los tests fallen rapido si el backend muere.
DEFAULT_TIMEOUT_SECONDS = 10


class TaskManagerClientError(Exception):
    """Error de alto nivel del SDK.

    Envuelve las excepciones de ``requests`` para que la app movil
    pueda hacer ``except TaskManagerClientError`` sin acoplarse a la
    libreria HTTP subyacente. Tambien se lanza ante respuestas 4xx/5xx.
    """

    def __init__(self, message: str, status_code: Optional[int] = None) -> None:
        super().__init__(message)
        self.status_code = status_code


@dataclass(frozen=True)
class Task:
    """Representacion inmutable de una tarea para la capa mobile.

    Se usa ``frozen=True`` porque las pantallas no deben mutar los
    objetos directamente: cualquier cambio se envia al backend via
    ``update_task`` y el backend devuelve la version autoritativa.
    """

    id: int  # noqa: A003  - corresponde al campo del backend
    title: str
    description: str
    status: str
    priority: str
    category_id: Optional[int]

    @classmethod
    def from_dict(cls, payload: dict[str, Any]) -> "Task":
        """Construye un ``Task`` a partir del JSON del backend.

        Hace defensivamente ``payload.get(...)`` porque distintos
        endpoints (lista vs detalle) pueden omitir campos opcionales.
        """
        return cls(
            id=int(payload["id"]),
            title=str(payload["title"]),
            description=str(payload.get("description", "")),
            status=str(payload.get("status", "pending")),
            priority=str(payload.get("priority", "medium")),
            category_id=(
                int(payload["category_id"])
                if payload.get("category_id") is not None
                else None
            ),
        )


class TaskManagerClient:
    """Cliente HTTP de alto nivel para el Task Manager API.

    Parameters
    ----------
    base_url:
        URL base del backend. Sin slash final. En produccion seria la
        URL publica; en tests puede ser ``http://localhost:5000`` o
        la URL de un Testcontainer.
    session:
        ``requests.Session`` opcional. Inyectarla permite reusar
        connection pooling y, en tests, sustituirla por un mock o por
        ``requests-mock``. Si no se pasa, se crea una nueva.
    timeout:
        Timeout en segundos para cada request. La app movil debe
        respetar este limite para no congelar la UI.
    """

    def __init__(
        self,
        base_url: str,
        session: Optional[requests.Session] = None,
        timeout: int = DEFAULT_TIMEOUT_SECONDS,
    ) -> None:
        # Normalizamos la URL para evitar dobles slashes - es un bug
        # comun cuando se concatena con ``f"{base}/api/tasks"``.
        self.base_url = base_url.rstrip("/")
        self.session = session or requests.Session()
        self.timeout = timeout

    # ------------------------------------------------------------------
    # Helpers privados
    # ------------------------------------------------------------------
    def _url(self, path: str) -> str:
        # ``path`` siempre debe empezar con ``/``; lo aseguramos para
        # que un olvido del programador no genere URLs invalidas.
        if not path.startswith("/"):
            path = "/" + path
        return f"{self.base_url}{path}"

    def _request(self, method: str, path: str, **kwargs: Any) -> Any:
        """Envuelve ``requests.request`` con manejo uniforme de errores."""
        try:
            response = self.session.request(
                method, self._url(path), timeout=self.timeout, **kwargs
            )
        except requests.RequestException as exc:
            # Conectividad caida, DNS, timeout: todo se convierte en
            # un error de dominio para que la UI muestre "sin conexion".
            raise TaskManagerClientError(f"Network error: {exc}") from exc

        if response.status_code >= 400:
            # Intentamos extraer el mensaje JSON del backend; si no es
            # JSON valido caemos a un mensaje generico con el status.
            try:
                payload = response.json()
                message = payload.get("error") or payload.get("message") or str(payload)
            except ValueError:
                message = response.text or f"HTTP {response.status_code}"
            raise TaskManagerClientError(
                f"API error {response.status_code}: {message}",
                status_code=response.status_code,
            )

        # Algunos endpoints (DELETE) devuelven 204 sin body.
        if response.status_code == 204 or not response.content:
            return None
        return response.json()

    # ------------------------------------------------------------------
    # Health
    # ------------------------------------------------------------------
    def health(self) -> dict[str, Any]:
        """Comprueba que el backend responde. La app movil llama esto
        al arrancar para mostrar un banner offline si el backend no
        esta disponible."""
        return self._request("GET", "/api/health")

    # ------------------------------------------------------------------
    # Tasks
    # ------------------------------------------------------------------
    def list_tasks(
        self,
        status: Optional[str] = None,
        priority: Optional[str] = None,
        category_id: Optional[int] = None,
    ) -> list[Task]:
        """Devuelve las tareas filtradas por los parametros opcionales.

        El backend acepta los mismos filtros como query params; el SDK
        solo los reenvia. Si todos son ``None`` se traen todas.
        """
        params: dict[str, Any] = {}
        if status is not None:
            params["status"] = status
        if priority is not None:
            params["priority"] = priority
        if category_id is not None:
            params["category_id"] = category_id

        payload = self._request("GET", "/api/tasks", params=params)
        # El backend devuelve tanto ``[...]`` directo como ``{"tasks": [...]}``
        # segun la version; soportamos ambas formas.
        if isinstance(payload, dict):
            payload = payload.get("tasks", [])
        return [Task.from_dict(item) for item in payload]

    def get_task(self, task_id: int) -> Task:
        """Devuelve una tarea por id."""
        payload = self._request("GET", f"/api/tasks/{task_id}")
        return Task.from_dict(payload)

    def create_task(
        self,
        title: str,
        description: str = "",
        priority: str = "medium",
        category_id: Optional[int] = None,
    ) -> Task:
        """Crea una tarea nueva.

        El backend asigna ``status='pending'`` por defecto, asi que el
        SDK no lo expone aqui para no inducir errores ("crear ya
        completada" no tiene sentido en el flujo del usuario).
        """
        body: dict[str, Any] = {
            "title": title,
            "description": description,
            "priority": priority,
        }
        if category_id is not None:
            body["category_id"] = category_id
        payload = self._request("POST", "/api/tasks", json=body)
        return Task.from_dict(payload)

    def update_task(self, task_id: int, **changes: Any) -> Task:
        """Actualiza campos de una tarea. Solo los keys provistos."""
        if not changes:
            # Llamar update sin cambios es casi siempre un bug; mejor
            # fallar rapido que hacer un PUT vacio que gaste red.
            raise ValueError("update_task requires at least one field to change")
        payload = self._request("PUT", f"/api/tasks/{task_id}", json=changes)
        return Task.from_dict(payload)

    def complete_task(self, task_id: int) -> Task:
        """Atajo idiomatico para marcar como completada."""
        return self.update_task(task_id, status="completed")

    def delete_task(self, task_id: int) -> None:
        """Borra una tarea. Idempotente desde el lado del cliente:
        si el backend devuelve 404, lo traducimos a no-op porque la
        UI ya considera la tarea borrada."""
        try:
            self._request("DELETE", f"/api/tasks/{task_id}")
        except TaskManagerClientError as exc:
            if exc.status_code == 404:
                return
            raise
