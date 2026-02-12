from typing import Dict, List
from Domains.user import User

class UserRepository:
    def __init__(self):
        self._users: Dict[str, User] = {}

    def add(self, user: User):
        if user.user_id in self._users:
            raise ValueError("User already exists")
        self._users[user.user_id] = user

    def find_by_id(self, user_id: str) -> User:
        return self._users.get(user_id)

    def exists(self, user_id: str) -> bool:
        return user_id in self._users

    def list_all(self) -> List[User]:
        return list(self._users.values())

    def save(self, user: User):
        self._users[user.user_id] = user
