from src.repository import TaskRepository
from src.controller import TaskController
from pytest import fixture
from unittest.mock import Mock

@fixture
def repository() -> Mock:
    return Mock(TaskRepository)

@fixture
def controller(repository: Mock) -> TaskController:
    return TaskController(repository=repository)

def test_TaskController_add_user_returns_from_repository(controller:TaskController, repository: Mock) -> None:
    repository.add_task.return_value = None
    actual = controller.add_task({"task_name":"test","user_id":2,"due_date":"2025-10-13"})
    expected = None
    assert expected == actual

def test_TaskController_add_user_returns_from_repository_with_priority(controller:TaskController, repository: Mock) -> None:
    repository.add_task.return_value = None
    actual = controller.add_task({"task_name":"test","user_id":2,"due_date":"2025-10-13","priority":"high"})
    expected = None
    assert expected == actual

def test_TaskController_add_user_returns_from_repository_with_status(controller:TaskController, repository: Mock) -> None:
    repository.add_task.return_value = None
    actual = controller.add_task({"task_name":"test","user_id":2,"status":"in-progress","due_date":"2025-10-13"})
    expected = None
    assert expected == actual

def test_TaskController_add_user_returns_error_with_none(controller:TaskController) -> None:
    actual = controller.add_task({"user_id":2,"status":"in-progress","due_date":"2025-10-13"})
    assert ValueError == actual

def test_TaskController_add_user_returns_error_with_wrong_priority(controller:TaskController) -> None:
    actual = controller.add_task({"task_name":"test","user_id":2,"due_date":"2025-10-13","priority":"error"})
    assert ValueError == actual

def test_TaskController_add_user_returns_error_with_wrong_status(controller:TaskController) -> None:
    actual = controller.add_task({"task_name":"test","user_id":2,"status":"error","due_date":"2025-10-13"})
    assert ValueError == actual
