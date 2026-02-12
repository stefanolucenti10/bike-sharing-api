from Repositories.user_repository import UserRepository
from Domains.user import User
import uuid


class UserService:
    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo

    def create_user(self, email: str) -> User:
        user_id = str(uuid.uuid4())
        user = User(user_id=user_id, email=email)
        self.user_repo.add(user)
        return user

    def can_user_rent(self, user_id: str) -> bool:
        user = self.user_repo.find_by_id(user_id)
        return bool(user) and not user.has_active_rental

    def find_user(self, user_id: str) -> User:
        return self.user_repo.find_by_id(user_id)
