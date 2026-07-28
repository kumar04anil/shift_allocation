"""
Allocation execution failure.
"""

from app.allocation_engine.exception.allocation_engine_exception import (
    AllocationEngineException,
)


class AllocationFailedException(AllocationEngineException):
    """
    Raised when allocation execution fails unexpectedly.
    """

    def __init__(
        self,
        message: str,
        error_code: str = "ALLOCATION_FAILED",
        details: dict | None = None,
    ):
        super().__init__(
            message=message,
            error_code=error_code,
            details=details,
        )