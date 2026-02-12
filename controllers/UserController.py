class UserController:
    def __init__(self, user_service):
        self.user_service = user_service

    def register_user_flow(self, email: str):
        return self.user_service.create_user(email)

    def find_user(self, user_id: str):
        return self.user_service.find_user(user_id)
