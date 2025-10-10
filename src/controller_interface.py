from abc import ABC, abstractmethod
from src.repository_interface import Repository

class Controller(ABC):
    def __init__(self, repository: Repository):
        self._repository = repository

    @abstractmethod
    def get(self) -> list[dict]:
        ...

    @abstractmethod
    def post(self,data:dict) -> None | ValueError:
        ...

    @abstractmethod
    def edit(self,data:dict,id:int) -> None | ValueError:
        ...

    @abstractmethod
    def delete(self,id:int) -> None | ValueError:
        ...