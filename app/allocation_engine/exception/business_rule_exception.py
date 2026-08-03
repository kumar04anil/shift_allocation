"""
Business rule violation exception.
"""

from app.allocation_engine.exception.allocation_engine_exception import (
    AllocationEngineException,
)


class BusinessRuleException(AllocationEngineException):
    """
    Raised when a mandatory business rule is violated.
    """

    def __init__(
        self,
        message: str,
        error_code: str = "BUSINESS_RULE_ERROR",
        details: dict | None = None,
    ):
        super().__init__(
            message=message,
            error_code=error_code,
            details=details,
        )