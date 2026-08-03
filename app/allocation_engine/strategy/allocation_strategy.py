"""
Allocation strategy contract.
"""

from abc import ABC, abstractmethod

from app.allocation_engine.context.allocation_context import AllocationContext
from app.allocation_engine.result.allocation_result import AllocationResult


class AllocationStrategy(ABC):
    """
    Defines allocation strategy contract.
    """

    @abstractmethod
    def allocate(
        self,
        context: AllocationContext,
    ) -> AllocationResult:
        """
        Execute allocation logic.
        """
        pass