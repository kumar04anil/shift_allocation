"""
Base validator contract for Allocation Engine.
"""

from abc import ABC, abstractmethod

from app.allocation_engine.context.allocation_context import (
    AllocationContext,
)
from app.allocation_engine.result.validation_result import (
    ValidationResult,
)


class AllocationValidator(ABC):
    """
    Base validator implemented by all allocation validators.
    """

    @abstractmethod
    def validate(
        self,
        context: AllocationContext,
    ) -> ValidationResult:
        """
        Validate AllocationContext.
        """
        raise NotImplementedError