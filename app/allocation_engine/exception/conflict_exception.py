"""
Conflict exception.
"""

from app.allocation_engine.exception.allocation_engine_exception import (
    AllocationEngineException,
)


class ConflictException(AllocationEngineException):
    """
    Raised when allocation conflicts cannot be resolved.
    """

    def __init__(
        self,
        message: str,
        error_code: str = "CONFLICT_ERROR",
        details: dict | None = None,
    ):
        super().__init__(
            message=message,
            error_code=error_code,
            details=details,
        )