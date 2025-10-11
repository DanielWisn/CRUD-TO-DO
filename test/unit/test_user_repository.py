from pytest import fixture
from unittest.mock import MagicMock
from src.user_repository import UserRepository
from src.models import User
from datetime import datetime
from flask import Flask

@fixture
def app_with_mock_session():
    app = Flask(__name__)
    with app.app_context():
        app._session = MagicMock()
        yield app, app._session

def test_post(app_with_mock_session: tuple[Flask, MagicMock]) -> None:
    mock_session = app_with_mock_session[1]

    task_data = {
        "username": "Test",
        "role": "Admin",
    }

    UserRepository.post(task_data)

    args = mock_session.add.call_args[0]
    user_obj = args[0]
    assert user_obj.username == "Test"
    assert user_obj.role == "Admin"
    mock_session.commit.assert_called()

def test_get() -> None:
    fake_user = MagicMock(spec=User)
    fake_user.username = "Test"
    fake_user.role = "Admin"
    fake_user.created_at = datetime(2025, 10, 9)

    User.query = MagicMock()
    User.query.all.return_value = [fake_user]

    users = UserRepository.get()

    user_dict = users[0]
    assert user_dict["username"] == "Test"
    assert user_dict["role"] == "Admin"
    assert user_dict["created_at"] == fake_user.created_at.isoformat()

def test_edit(app_with_mock_session: tuple[Flask, MagicMock]) -> None:
    mock_session = app_with_mock_session[1]
    fake_user = MagicMock(spec=User)
    fake_user.id = 1
    fake_user.username = "Test"
    fake_user.role = "Admin"
    fake_user.created_at = datetime(2025, 10, 9)

    mock_session.get.return_value = fake_user

    user_data = {
        "username": "AlsoTest",
        "role": "NotAdmin"
    }

    UserRepository.edit(user_data,1)

    args = mock_session.add.call_args[0]
    user_obj = args[0]
    mock_session.get.assert_called_with(User, 1)
    mock_session.delete.assert_called_with(fake_user)
    assert user_obj.username == "AlsoTest"
    assert user_obj.role == "NotAdmin"
    mock_session.commit.assert_called()

def test_edit_returns_error_when_user_dosent_exist(app_with_mock_session: tuple[Flask, MagicMock]) -> None:
    mock_session = app_with_mock_session[1]

    task_data = {
        "username": "AlsoTest",
        "role": "Admin"
    }

    mock_session.get.return_value = None

    assert UserRepository.edit(task_data,1) == ValueError

def test_delete(app_with_mock_session: tuple[Flask, MagicMock]) -> None:
    mock_session = app_with_mock_session[1]
    fake_user = MagicMock(spec=User)
    fake_user.id = 1
    fake_user.username = "Test"
    fake_user.role = "Admin"
    fake_user.created_at = datetime(2025, 10, 9)

    mock_session.get.return_value = fake_user

    UserRepository.delete(1)

    mock_session.get.assert_called_with(User, 1)
    mock_session.delete.assert_called_with(fake_user)
    mock_session.commit.assert_called()

def test_delete_user_dosent_exist(app_with_mock_session: tuple[Flask, MagicMock]) -> None:
    mock_session = app_with_mock_session[1]

    mock_session.get.return_value = None
    
    assert UserRepository.delete(1) == ValueError