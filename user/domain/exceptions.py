class UserDomainException(Exception):
    """Base exception for user domain"""
    pass


class UserNotFoundException(UserDomainException):
    """Raised when user is not found"""
    def __init__(self, email: str):
        self.email = email
        super().__init__(f"User with email '{email}' not found")


class UserAlreadyExistsException(UserDomainException):
    """Raised when user already exists"""
    def __init__(self, email: str):
        self.email = email
        super().__init__(f"User with email '{email}' already exists")
