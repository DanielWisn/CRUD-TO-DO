from src.user_repository import UserRepository
from src.user_controller import UserController
from pytest import fixture
from unittest.mock import Mock

@fixture
def repository() -> Mock:
    return Mock(UserRepository)

@fixture
def controller(repository: Mock) -> UserController:
    return UserController(repository=repository)

def test_UserController_post_returns_from_repository(controller:UserController, repository: Mock) -> None:
    repository.post.return_value = None
    actual = controller.post({"username":"test","role":"Admin"})
    expected = None
    assert expected == actual

def test_UserController_post_returns_error_with_none(controller:UserController) -> None:
    actual = controller.post({"username":"test"})
    assert ValueError == actual

def test_UserController_get_returns_from_repository(controller:UserController, repository: Mock) -> None:
    repository.get.return_value = {"id":1,"username":"Test","role":"Admin","created_at":"2025-10-04"}
    actual = controller.get()
    expected = {"id":1,"username":"Test","role":"Admin","created_at":"2025-10-04"}
    assert expected == actual

def test_UserController_edit_returns_from_repository(controller:UserController, repository: Mock) -> None:
    repository.edit.return_value = None
    actual = controller.edit({"username":"test","role":"Admin"},1)
    expected = None
    assert expected == actual

def test_UserController_edit_returns_error_with_none(controller:UserController) -> None:
    actual = controller.edit({"username":"test"},1)
    assert ValueError == actual

def test_UserController_edit_returns_error_with_id_none(controller:UserController) -> None:
    actual = controller.edit({"username":"test","role":"Admin"},None)
    assert ValueError == actual

def test_UserController_edit_returns_error_from_repository(controller:UserController, repository: Mock) -> None:
    repository.edit.return_value = ValueError
    actual = controller.edit({"username":"test","role":"Admin"},1)
    assert ValueError == actual

def test_UserController_delete_returns_from_repository(controller:UserController, repository: Mock) -> None:
    repository.delete.return_value = None
    actual = controller.delete(1)
    expected = None
    assert expected == actual

def test_UserController_delete_returns_error_from_repository(controller:UserController, repository: Mock) -> None:
    repository.delete.return_value = ValueError
    actual = controller.delete(1)
    expected = ValueError
    assert expected == actual

def test_UserController_delete_returns_error_when_id_none(controller:UserController) -> None:
    actual = controller.delete(None)
    expected = ValueError
    assert expected == actual

def test_UserController_delete_returns_error_when_id_not_int(controller:UserController) -> None:
    actual = controller.delete("1")
    expected = ValueError
    assert expected == actual