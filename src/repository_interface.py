from abc import ABC, abstractmethod

class Repository(ABC):

    @abstractmethod
    def post(data: dict) -> None:
        ...

    @abstractmethod
    def get() -> list[dict]:
        ...

    @abstractmethod
    def edit(data: dict,id:int) -> None | ValueError:
        ...
    
    @abstractmethod
    def delete(id:int) -> None | ValueError:
        ...
    