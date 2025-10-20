from typing import Any
from flask import Flask
from sqlalchemy import create_engine
from dataclasses import dataclass
from sqlalchemy.orm import scoped_session, sessionmaker
from api_intefrace import BaseAPI

from models import Base
from task_controller import TaskController
from task_repository import TaskRepository
from user_controller import UserController
from user_repository import UserRepository

@dataclass
class Settings:
    DATABASE_URL: str

class AppFlask(Flask):
    def __init__(self, *args,settings: Settings = None, **kwargs) -> None:
        super().__init__(*args,**kwargs)
        self._settings = settings
        self._session = None

    def run(self,
            host: str | None = None,
            port: int | None = None,
            debug: bool | None = None,
            load_dotenv: bool = True,
            **options: Any,
    ) -> None:
        engine = create_engine(self._settings.DATABASE_URL)
        self._session = scoped_session(sessionmaker(engine))
        Base.metadata.create_all(engine)
        Base.query = self._session.query_property()
        super().run(
            host=host,
            port=port,
            debug=debug,
            load_dotenv=load_dotenv,
            **options,
        )

settings = Settings(
    DATABASE_URL="postgresql://admin:admin@localhost:5431/db",
)

app = AppFlask(__name__, settings=settings)

class TaskAPI(BaseAPI):
    def __init__(self, controller):
        super().__init__(controller)

class UserAPI(BaseAPI):
    def __init__(self, controller):
        super().__init__(controller)

TaskController = TaskController(TaskRepository())
UserController = UserController(UserRepository())

TaskView = TaskAPI.as_view('TaskAPI', controller=TaskController)
UserView = UserAPI.as_view('UserView', controller=UserController)
app.add_url_rule('/getTask/', view_func=TaskView, methods=['GET'])
app.add_url_rule('/postTask/', view_func=TaskView, methods=['POST'])
app.add_url_rule('/patchTask/<int:item_id>', view_func=TaskView, methods=['PATCH'])
app.add_url_rule('/deleteTask/<int:item_id>', view_func=TaskView, methods=['DELETE'])

app.add_url_rule('/getUser/', view_func=UserView, methods=['GET'])
app.add_url_rule('/postUser/', view_func=UserView, methods=['POST'])
app.add_url_rule('/patchUser/<int:item_id>', view_func=UserView, methods=['PATCH'])
app.add_url_rule('/deleteUser/<int:item_id>', view_func=UserView, methods=['DELETE'])

if __name__ == '__main__':
    app.run()