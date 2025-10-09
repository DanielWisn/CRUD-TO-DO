from src.repository import TaskRepository
from src.models import PriorityEnum , StatusEnum

class TaskController:
    def __init__(self, repository : TaskRepository) -> None:
        self._repository = repository

    def add_task(self,task:dict) -> None | ValueError:
        try:
            task_name = task["task_name"]
            user_id = task["user_id"]
            due_date = task["due_date"]
        except KeyError:
            return ValueError

        if task_name is None or user_id is None or due_date is None:
            return ValueError

        add_priority = False
        add_status = False

        try:
            if task["status"] != None:
                task["status"] = StatusEnum(task["status"])
                add_status = True
        except KeyError:
            pass
        except ValueError:
            return ValueError
        try:
            if task["priority"] != None:
                task["priority"] = PriorityEnum(task["priority"])
                add_priority = True
        except KeyError:
            pass
        except ValueError:
            return ValueError
        
        self._repository.add_task(task,add_priority,add_status)

    def get_tasks(self) -> list[dict]:
        return self._repository.get_tasks()
    
    def edit_task(self,task:dict,task_id:int) -> None | ValueError:
        try:
            task_name = task["task_name"]
            user_id = task["user_id"]
            due_date = task["due_date"]
        except KeyError:
            return ValueError

        if task_name is None or user_id is None or due_date is None:
            return ValueError

        add_priority = False
        add_status = False

        try:
            if task["status"] != None:
                task["status"] = StatusEnum(task["status"])
                add_status = True
        except KeyError:
            pass
        except ValueError:
            return ValueError
        try:
            if task["priority"] != None:
                task["priority"] = PriorityEnum(task["priority"])
                add_priority = True
        except KeyError:
            pass
        except ValueError:
            return ValueError
        
        if self._repository.edit_task(task,task_id,add_priority,add_status) == ValueError:
            return ValueError

    def delete_task(self,task_id:int) -> None | ValueError:
        if task_id == None or isinstance(task_id,int) == False:
            return ValueError
        
        if self._repository.delete_task(task_id) == ValueError:
            return ValueError