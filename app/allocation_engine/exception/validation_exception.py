"""
Validation exception for the Allocation Engine.
"""

from app.allocation_engine.exception.allocation_engine_exception import (
    AllocationEngineException,
)


class ValidationException(AllocationEngineException):
    """
    Raised when validation fails before allocation begins.
    """

    def __init__(
        self,
        message: str,
        error_code: str = "VALIDATION_ERROR",
        details: dict | None = None,
    ):
        super().__init__(
            message=message,
            error_code=error_code,
            details=details,
        )