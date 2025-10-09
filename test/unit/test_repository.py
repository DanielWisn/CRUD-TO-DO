from pytest import fixture
from unittest.mock import MagicMock, patch
from src.repository import TaskRepository
from src.models import Task, StatusEnum, PriorityEnum
from datetime import datetime
from flask import Flask

@fixture
def app_with_mock_session():
    app = Flask(__name__)
    with app.app_context():
        app._session = MagicMock()
        yield app, app._session

def test_add_task(app_with_mock_session: tuple[Flask, MagicMock]) -> None:
    mock_session = app_with_mock_session[1]

    task_data = {
        "task_name": "Test",
        "user_id": 1,
        "due_date": datetime(2025, 10, 14),
    }

    TaskRepository.add_task(task_data)

    args = mock_session.add.call_args[0]
    task_obj = args[0]
    assert task_obj.task_name == "Test"
    assert task_obj.user_id == 1
    assert task_obj.due_date == datetime(2025, 10, 14)
    mock_session.commit.assert_called()

def test_add_task_with_status(app_with_mock_session: tuple[Flask, MagicMock]) -> None:
    mock_session = app_with_mock_session[1]

    task_data = {
        "task_name": "Test",
        "user_id": 1,
        "due_date": datetime(2025, 10, 14),
        "status": StatusEnum.pending
    }

    TaskRepository.add_task(task_data,status=True)

    args = mock_session.add.call_args[0]
    task_obj = args[0]
    assert task_obj.task_name == "Test"
    assert task_obj.user_id == 1
    assert task_obj.due_date == datetime(2025, 10, 14)
    assert task_obj.status == StatusEnum.pending

    mock_session.commit.assert_called()

def test_add_task_with_priority(app_with_mock_session: tuple[Flask, MagicMock]) -> None:
    mock_session = app_with_mock_session[1]

    task_data = {
        "task_name": "Test",
        "user_id": 1,
        "due_date": datetime(2025, 10, 14),
        "priority": PriorityEnum.low
    }

    TaskRepository.add_task(task_data,priority=True)

    args = mock_session.add.call_args[0]
    task_obj = args[0]
    assert task_obj.task_name == "Test"
    assert task_obj.user_id == 1
    assert task_obj.due_date == datetime(2025, 10, 14)
    assert task_obj.priority == PriorityEnum.low

    mock_session.commit.assert_called()

def test_get_tasks() -> None:
    fake_task = MagicMock(spec=Task)
    fake_task.task_name = "Test"
    fake_task.user_id = 1
    fake_task.created_at = datetime(2025, 10, 9)
    fake_task.status = StatusEnum.pending
    fake_task.due_date = datetime(2025, 10, 10)
    fake_task.priority = PriorityEnum.high

    Task.query = MagicMock()
    Task.query.all.return_value = [fake_task]

    tasks = TaskRepository.get_tasks()

    task_dict = tasks[0]
    assert task_dict["task_name"] == "Test"
    assert task_dict["user_id"] == 1
    assert task_dict["created_at"] == fake_task.created_at.isoformat()
    assert task_dict["due_date"] == fake_task.due_date.isoformat()
    assert task_dict["status"] == "pending"
    assert task_dict["priority"] == "high"

def test_edit_task(app_with_mock_session: tuple[Flask, MagicMock]) -> None:
    mock_session = app_with_mock_session[1]
    fake_task = MagicMock(spec=Task)
    fake_task.id = 1
    fake_task.task_name = "Test"
    fake_task.user_id = 1
    fake_task.created_at = datetime(2025, 10, 9)
    fake_task.status = StatusEnum.pending
    fake_task.due_date = datetime(2025, 10, 14)
    fake_task.priority = PriorityEnum.high

    mock_session.get.return_value = fake_task

    task_data = {
        "task_name": "AlsoTest",
        "user_id": 1,
        "due_date": datetime(2025, 10, 16),
        "status": StatusEnum.completed,
        "priority": PriorityEnum.low
    }

    TaskRepository.edit_task(task_data,1,priority=True,status=True)

    args = mock_session.add.call_args[0]
    task_obj = args[0]
    mock_session.get.assert_called_with(Task, 1)
    mock_session.delete.assert_called_with(fake_task)
    assert task_obj.task_name == "AlsoTest"
    assert task_obj.user_id == 1
    assert task_obj.due_date == datetime(2025, 10, 16)
    assert task_obj.status == StatusEnum.completed
    assert task_obj.priority == PriorityEnum.low
    mock_session.commit.assert_called()

def test_edit_task_returns_error_when_task_dosent_exist(app_with_mock_session: tuple[Flask, MagicMock]) -> None:
    mock_session = app_with_mock_session[1]

    task_data = {
        "task_name": "AlsoTest",
        "user_id": 1,
        "due_date": datetime(2025, 10, 16),
    }

    mock_session.get.return_value = None

    assert TaskRepository.edit_task(task_data,1) == ValueError

def test_delete_task(app_with_mock_session: tuple[Flask, MagicMock]) -> None:
    mock_session = app_with_mock_session[1]
    fake_task = MagicMock(spec=Task)
    fake_task.id = 1
    fake_task.task_name = "Test"
    fake_task.user_id = 1
    fake_task.created_at = datetime(2025, 10, 9)
    fake_task.status = StatusEnum.pending
    fake_task.due_date = datetime(2025, 10, 14)
    fake_task.priority = PriorityEnum.high

    mock_session.get.return_value = fake_task

    TaskRepository.delete_task(1)

    mock_session.get.assert_called_with(Task, 1)
    mock_session.delete.assert_called_with(fake_task)
    mock_session.commit.assert_called()

def test_delete_task_task_dosent_exist(app_with_mock_session: tuple[Flask, MagicMock]) -> None:
    mock_session = app_with_mock_session[1]

    mock_session.get.return_value = None
    
    assert TaskRepository.delete_task(1) == ValueError