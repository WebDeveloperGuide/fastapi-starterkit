class AppException(Exception):
    def __init__(self, message: str, status_code: int = 400):
        self.message = message
        self.status_code = status_code


class UserAlreadyExists(AppException):
    def __init__(self, message: str = "User already exists"):
        super().__init__(message=message, status_code=409)


class InvalidCredentials(AppException):
    def __init__(self, message: str = "Invalid email or password"):
        super().__init__(message=message, status_code=401)


class NotFound(AppException):
    def __init__(self, message="Resource not found"):
        super().__init__(message=message, status_code=404)
