from typing import Any
from flask import Flask, current_app
from sqlalchemy import create_engine
from dataclasses import dataclass
from sqlalchemy.orm import scoped_session, sessionmaker

from models import Base, User, Task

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

@app.get("/hello")
def hello_database() -> None:
    user = User(id=1,username="AdamMickiewicz",role="Poeta")
    task = Task(id=1,task_name="Dziady 1",user_id=1,due_date="2025-10-13")
    current_app._session.add(task)
    current_app._session.add(user)
    current_app._session.commit()

app.run(host="localhost", port=8080, debug=True)