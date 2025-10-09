from flask import current_app
from src.models import Task, User

class TaskRepository:
    @staticmethod
    def add_task(task: dict, priority: bool = False, status: bool = False) -> None:
        task_kwargs = {
            "task_name": task["task_name"],
            "user_id": task["user_id"],
            "due_date": task["due_date"]
        }
    
        if priority:
            task_kwargs["priority"] = task["priority"]
        if status:
            task_kwargs["status"] = task["status"]

        new_task = Task(**task_kwargs)
        current_app._session.add(new_task)
        current_app._session.commit()

    @staticmethod
    def get_tasks() -> list[dict]:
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
    def edit_task(task: dict,task_id:int, priority: bool = False, status: bool = False) -> None | ValueError:
        task_kwargs = {
            "task_name": task["task_name"],
            "user_id": task["user_id"],
            "due_date": task["due_date"]
        }
    
        if priority:
            task_kwargs["priority"] = task["priority"]
        if status:
            task_kwargs["status"] = task["status"]

        task_to_edit = current_app._session.get(Task,task_id)
        if(task_to_edit == None):
            return ValueError
        else:
            current_app._session.delete(task_to_edit)
            current_app._session.commit()
            new_task = Task(**task_kwargs)
            current_app._session.add(new_task)
            current_app._session.commit()

    @staticmethod
    def delete_task(task_id:int) -> None | ValueError:
        task_to_delete = current_app._session.get(Task,task_id)
        if(task_to_delete == None):
            return ValueError
        else:
            current_app._session.delete(task_to_delete)
            current_app._session.commit()