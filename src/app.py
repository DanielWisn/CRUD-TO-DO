from typing import Any
from flask import Flask, jsonify, request, Response
from sqlalchemy import create_engine
from dataclasses import dataclass
from sqlalchemy.orm import scoped_session, sessionmaker
from http import HTTPStatus
from flask.views import MethodView

from models import Base
from controller import TaskController
from repository import TaskRepository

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

# @app.get("/hello")
# def hello_database() -> None:
    # user = User(username="Test",role="Admin")
    # task = Task(task_name="test",user_id=1,due_date="2025-10-13")
    # current_app._session.add(task)
    # current_app._session.add(user)
    # current_app._session.commit()

# @app.post("/addtask")
# def add_task() -> HTTPStatus:
#     repository = TaskRepository()
#     controller = TaskController(repository=repository)
#     task = request.json
#     if controller.add_task(task) == ValueError:
#         return jsonify(),HTTPStatus.BAD_REQUEST
#     else:
#         return jsonify(),HTTPStatus.ACCEPTED
    
# @app.get("/gettasks")
# def get_tasks() -> HTTPStatus:
#     repository = TaskRepository()
#     controller = TaskController(repository=repository)
#     data = controller.get_tasks()
#     if data == ValueError:
#         return jsonify(),HTTPStatus.BAD_REQUEST
#     else:
#         return data, HTTPStatus.OK

# app.run(host="localhost", port=8080, debug=True)

class ToDoAPI(MethodView):
    def __init__(self) -> None:
        self.repository = TaskRepository()
        self.controller = TaskController(self.repository)
    
    def get(self) -> Response:
        data = self.controller.get_tasks()
        if data == ValueError:
            return jsonify(),HTTPStatus.BAD_REQUEST
        else:
            return data, HTTPStatus.OK

    def post(self) -> Response:
        task = request.json
        if self.controller.add_task(task) == ValueError:
            return jsonify(),HTTPStatus.BAD_REQUEST
        else:
            return jsonify(),HTTPStatus.ACCEPTED
        
    def patch(self, task_id:int) -> Response:
        task = request.json
        if self.controller.edit_task(task,task_id) == ValueError:
            return jsonify(),HTTPStatus.BAD_REQUEST
        else:
            return jsonify(),HTTPStatus.ACCEPTED
        
ToDoView = ToDoAPI.as_view('ToDoAPI')
app.add_url_rule('/getTask/', view_func=ToDoView)
app.add_url_rule('/postTask/', view_func=ToDoView)
app.add_url_rule('/patchTask/<int:task_id>', view_func=ToDoView)

if __name__ == '__main__':
    app.run()