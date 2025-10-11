from flask import current_app
from src.models import User
from src.repository_interface import Repository

class UserRepository(Repository):
    @staticmethod
    def post(data: dict) -> None:
        user_kwargs = {
            "username": data["username"],
            "role": data["role"]
        }

        new_user = User(**user_kwargs)
        current_app._session.add(new_user)
        current_app._session.commit()

    @staticmethod
    def get() -> list[dict]:
        users = User.query.all()
        users_list = []
        for user in users:
            users_list.append({
                "id": user.id,
                "username": user.username,
                "role": user.role,
                "created_at": user.created_at.isoformat()
            })
        return users_list
    
    @staticmethod
    def edit(data: dict,id:int) -> None | ValueError:
        user_to_edit = current_app._session.get(User,id)
        if(user_to_edit == None):
            return ValueError
        else:
            current_app._session.delete(user_to_edit)
            current_app._session.commit()
            
            user_kwargs = {
                "username": data["username"],
                "role": data["role"]
            }

            new_user = User(**user_kwargs)
            current_app._session.add(new_user)
            current_app._session.commit()

    @staticmethod
    def delete(id:int) -> None | ValueError:
        user_to_delete = current_app._session.get(User,id)
        if(user_to_delete == None):
            return ValueError
        else:
            current_app._session.delete(user_to_delete)
            current_app._session.commit()