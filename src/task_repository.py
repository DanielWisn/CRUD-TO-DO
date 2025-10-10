from flask import current_app
from src.models import Task, User
from src.repository_interface import Repository

class TaskRepository(Repository):
    @staticmethod
    def post(data: dict) -> None:
        task_kwargs = {
            "task_name": data["task_name"],
            "user_id": data["user_id"],
            "due_date": data["due_date"]
        }
    
        if data["priority"] is not None:
            task_kwargs["priority"] = data["priority"]
        if data["status"] is not None:
            task_kwargs["status"] = data["status"]

        new_task = Task(**task_kwargs)
        current_app._session.add(new_task)
        current_app._session.commit()

    @staticmethod
    def get() -> list[dict]:
        tasks = Task.query.all()
        tasks_list = []
        for task in tasks:
            tasks_list.append({
                "task_name": task.task_name,
                "user_id": task.user_id,
                "created_at": task.created_at.isoformat(),
                "status": task.status.value,
                "due_date": task.due_date.isoformat(),
                "priority": task.priority.value,
            })
        return tasks_list
    
    @staticmethod
    def edit(data: dict,id:int) -> None | ValueError:
        task_kwargs = {
            "task_name": data["task_name"],
            "user_id": data["user_id"],
            "due_date": data["due_date"]
        }
    
        if data["priority"] is not None:
            task_kwargs["priority"] = data["priority"]
        if data["status"] is not None:
            task_kwargs["status"] = data["status"]

        task_to_edit = current_app._session.get(Task,id)
        if(task_to_edit == None):
            return ValueError
        else:
            current_app._session.delete(task_to_edit)
            current_app._session.commit()
            new_task = Task(**task_kwargs)
            current_app._session.add(new_task)
            current_app._session.commit()

    @staticmethod
    def delete(id:int) -> None | ValueError:
        task_to_delete = current_app._session.get(Task,id)
        if(task_to_delete == None):
            return ValueError
        else:
            current_app._session.delete(task_to_delete)
            current_app._session.commit()