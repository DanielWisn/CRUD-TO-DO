from src.task_repository import TaskRepository
from src.task_controller import TaskController
from pytest import fixture
from unittest.mock import Mock

@fixture
def repository() -> Mock:
    return Mock(TaskRepository)

@fixture
def controller(repository: Mock) -> TaskController:
    return TaskController(repository=repository)

def test_TaskController_post_returns_from_repository(controller:TaskController, repository: Mock) -> None:
    repository.post.return_value = None
    actual = controller.post({"task_name":"test","user_id":2,"due_date":"2025-10-13"})
    expected = None
    assert expected == actual

def test_TaskController_post_returns_from_repository_with_priority(controller:TaskController, repository: Mock) -> None:
    repository.post.return_value = None
    actual = controller.post({"task_name":"test","user_id":2,"due_date":"2025-10-13","priority":"high"})
    expected = None
    assert expected == actual

def test_TaskController_post_returns_from_repository_with_status(controller:TaskController, repository: Mock) -> None:
    repository.post.return_value = None
    actual = controller.post({"task_name":"test","user_id":2,"status":"in-progress","due_date":"2025-10-13"})
    expected = None
    assert expected == actual

def test_TaskController_post_returns_error_with_none(controller:TaskController) -> None:
    actual = controller.post({"user_id":2,"status":"in-progress","due_date":"2025-10-13"})
    assert ValueError == actual

def test_TaskController_post_returns_error_with_wrong_priority(controller:TaskController) -> None:
    actual = controller.post({"task_name":"test","user_id":2,"due_date":"2025-10-13","priority":"error"})
    assert ValueError == actual

def test_TaskController_post_returns_error_with_wrong_status(controller:TaskController) -> None:
    actual = controller.post({"task_name":"test","user_id":2,"status":"error","due_date":"2025-10-13"})
    assert ValueError == actual

def test_TaskController_get_returns_from_repository(controller:TaskController, repository: Mock) -> None:
    repository.get.return_value = {"task_name":"Test","user_id":1,"created_at":"2025-10-04","status": "pending","due_date": "2025-10-13","priority": "medium"}
    actual = controller.get()
    expected = {"task_name":"Test","user_id":1,"created_at":"2025-10-04","status": "pending","due_date": "2025-10-13","priority": "medium"}
    assert expected == actual

def test_TaskController_edit_returns_from_repository(controller:TaskController, repository: Mock) -> None:
    repository.edit.return_value = None
    actual = controller.edit({"task_name":"test","user_id":2,"due_date":"2025-10-13"},1)
    expected = None
    assert expected == actual

def test_TaskController_edit_returns_from_repository_with_priority(controller:TaskController, repository: Mock) -> None:
    repository.edit.return_value = None
    actual = controller.edit({"task_name":"test","user_id":2,"due_date":"2025-10-13","priority":"high"},1)
    expected = None
    assert expected == actual

def test_TaskController_edit_returns_from_repository_with_status(controller:TaskController, repository: Mock) -> None:
    repository.edit.return_value = None
    actual = controller.edit({"task_name":"test","user_id":2,"status":"in-progress","due_date":"2025-10-13"},1)
    expected = None
    assert expected == actual

def test_TaskController_edit_returns_error_with_none(controller:TaskController) -> None:
    actual = controller.edit({"user_id":2,"status":"in-progress","due_date":"2025-10-13"},1)
    assert ValueError == actual

def test_TaskController_edit_returns_error_with_id_none(controller:TaskController) -> None:
    actual = controller.edit({"task_name":"test","user_id":2,"due_date":"2025-10-13"},None)
    assert ValueError == actual

def test_TaskController_edit_returns_error_with_wrong_priority(controller:TaskController) -> None:
    actual = controller.edit({"task_name":"test","user_id":2,"due_date":"2025-10-13","priority":"error"},1)
    assert ValueError == actual

def test_TaskController_edit_returns_error_with_wrong_status(controller:TaskController) -> None:
    actual = controller.edit({"task_name":"test","user_id":2,"status":"error","due_date":"2025-10-13"},1)
    assert ValueError == actual

def test_TaskController_edit_returns_error_from_repository(controller:TaskController, repository: Mock) -> None:
    repository.edit.return_value = ValueError
    actual = controller.edit({"task_name":"test","user_id":2,"due_date":"2025-10-13"},1)
    assert ValueError == actual

def test_TaskController_delete_returns_from_repository(controller:TaskController, repository: Mock) -> None:
    repository.delete.return_value = None
    actual = controller.delete(1)
    expected = None
    assert expected == actual

def test_TaskController_delete_returns_error_from_repository(controller:TaskController, repository: Mock) -> None:
    repository.delete.return_value = ValueError
    actual = controller.delete(1)
    expected = ValueError
    assert expected == actual

def test_TaskController_delete_returns_error_when_id_none(controller:TaskController) -> None:
    actual = controller.delete(None)
    expected = ValueError
    assert expected == actual

def test_TaskController_delete_returns_error_when_id_not_int(controller:TaskController) -> None:
    actual = controller.delete("1")
    expected = ValueError
    assert expected == actual