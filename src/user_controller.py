from src.user_repository import UserRepository
from src.controller_interface import Controller

class UserController(Controller):
    def __init__(self, repository : UserRepository) -> None:
        self._repository = repository

    def post(self,data:dict) -> None | ValueError:
        try:
            user_name = data["username"]
            role = data["role"]
        except KeyError:
            return ValueError

        if user_name is None or role is None:
            return ValueError
        
        self._repository.post(data)

    def get(self) -> list[dict]:
        return self._repository.get()
    
    def edit(self,data:dict,id:int) -> None | ValueError:
        try:
            user_name = data["username"]
            role = data["role"]
        except KeyError:
            return ValueError

        if user_name is None or role is None or id is None:
            return ValueError
        
        if self._repository.edit(data,id) == ValueError:
            return ValueError

    def delete(self,id:int) -> None | ValueError:
        if id == None or isinstance(id,int) == False:
            return ValueError
        
        if self._repository.delete(id) == ValueError:
            return ValueError