from src.task_repository import TaskRepository
from src.models import PriorityEnum , StatusEnum
from src.controller_interface import Controller

class TaskController(Controller):
    def __init__(self, repository : TaskRepository) -> None:
        self._repository = repository

    def post(self,data:dict) -> None | ValueError:
        try:
            task_name = data["task_name"]
            user_id = data["user_id"]
            due_date = data["due_date"]
        except KeyError:
            return ValueError

        if task_name is None or user_id is None or due_date is None:
            return ValueError

        add_priority = False
        add_status = False

        try:
            if data["status"] != None:
                data["status"] = StatusEnum(data["status"])
                add_status = True
        except KeyError:
            data["status"] = None
        except ValueError:
            return ValueError
        try:
            if data["priority"] != None:
                data["priority"] = PriorityEnum(data["priority"])
                add_priority = True
        except KeyError:
            data["priority"] = None
        except ValueError:
            return ValueError
        
        self._repository.post(data,add_priority,add_status)

    def get(self) -> list[dict]:
        return self._repository.get()
    
    def edit(self,data:dict,id:int) -> None | ValueError:
        try:
            task_name = data["task_name"]
            user_id = data["user_id"]
            due_date = data["due_date"]
        except KeyError:
            return ValueError

        if task_name is None or user_id is None or due_date is None:
            return ValueError

        try:
            if data["status"] != None:
                data["status"] = StatusEnum(data["status"])
        except KeyError:
            data["status"] = None
        except ValueError:
            return ValueError
        try:
            if data["priority"] != None:
                data["priority"] = PriorityEnum(data["priority"])
        except KeyError:
            data["priority"] = None
        except ValueError:
            return ValueError
        
        if self._repository.edit(data,id) == ValueError:
            return ValueError

    def delete(self,id:int) -> None | ValueError:
        if id == None or isinstance(id,int) == False:
            return ValueError
        
        if self._repository.delete(id) == ValueError:
            return ValueError