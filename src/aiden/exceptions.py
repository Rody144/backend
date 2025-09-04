class AidenError(Exception):
    """Base class for domain errors."""

class UserAlreadyExists(AidenError):
    def _init_(self, email: str):
        super()._init_(f"user with email '{email}' already exists")
        self.email = email

class UserNotFound(AidenError):
    def _init_(self, user_id: int):
        super()._init_(f"user with id '{user_id}' not found")
        self.user_id = user_id