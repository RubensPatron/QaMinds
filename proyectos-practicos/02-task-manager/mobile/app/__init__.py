"""Page objects + driver doubles para la app movil del Task Manager."""

from .fake_driver import FakeAppiumDriver, FakeElement
from .page_objects import (
    ACCESSIBILITY_ID,
    ID,
    XPATH,
    CreateTaskScreen,
    Locator,
    TaskListScreen,
    WebDriverLike,
)

__all__ = [
    "ACCESSIBILITY_ID",
    "CreateTaskScreen",
    "FakeAppiumDriver",
    "FakeElement",
    "ID",
    "Locator",
    "TaskListScreen",
    "WebDriverLike",
    "XPATH",
]
