from typing import Dict
from .models import User, CreateUserRequest, CreateUserResponse
from .exceptions import UserAlreadyExists, UserNotFound

class UserService:
    def __init__(self) -> None:  # <-- صحح اسم الدالة هنا
        self._users: Dict[int, User] = {}
        self._next_id: int = 1

    def reset(self):
        self._users = {}
        self._next_id = 1

    def create_user(self, req: CreateUserRequest) -> CreateUserResponse:
        if any(u.email == req.email for u in self._users.values()):
            raise UserAlreadyExists(req.email)
        user = User(id=self._next_id, name=req.name, email=req.email)
        self._users[self._next_id] = user
        self._next_id += 1
        return CreateUserResponse(id=user.id, message="created")

    def get_user(self, user_id: int) -> User:
        user = self._users.get(user_id)
        if not user:
            raise UserNotFound(user_id)
        return user