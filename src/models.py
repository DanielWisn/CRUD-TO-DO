from sqlalchemy import Column, Integer, String, ForeignKey, Enum, Date
from sqlalchemy.orm import declarative_base

import datetime
import enum

Base = declarative_base()

class StatusEnum(enum.Enum):
    pending = "pending"
    in_progress = "in-progress"
    completed = "completed"

class PriorityEnum(enum.Enum):
    low = "low"
    medium = "medium"
    high = "high"

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    username = Column(String(50))
    role = Column(String(50))
    created_at = Column(Date,default=datetime.datetime.now().date())

class Task(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True)
    task_name = Column(String(100))
    user_id = Column((ForeignKey("users.id")))
    created_at = Column(Date,default=datetime.datetime.now().date())
    status = Column(Enum(StatusEnum),default="pending")
    due_date = Column(Date)
    priority = Column(Enum(PriorityEnum),default="medium") 
