from fastapi import HTTPException
from fastapi import status


class APIException(HTTPException):
    """Base class for custom API exceptions."""

    def __init__(self, status_code: int, detail: str, headers: dict = None):
        super().__init__(status_code=status_code, detail=detail, headers=headers)


class TaskNotFound(APIException):
    """Exception raised when a requested task is not found."""

    def __init__(self, detail: str = "Task not found"):
        super().__init__(status_code=status.HTTP_404_NOT_FOUND, detail=detail)


class InvalidRequest(APIException):
    """Exception raised for invalid requests."""

    def __init__(self, detail: str = "Invalid request"):
        super().__init__(status_code=status.HTTP_400_BAD_REQUEST, detail=detail)


class Unauthorized(APIException):
    """Exception raised for unauthenticated requests."""

    def __init__(self, detail: str = "Unauthorized"):
        super().__init__(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=detail,
            headers={"WWW-Authenticate": "Bearer"},
        )


class Forbidden(APIException):
    """Exception raised for unauthorized requests."""

    def __init__(self, detail: str = "Forbidden"):
        super().__init__(status_code=status.HTTP_403_FORBIDDEN, detail=detail)
