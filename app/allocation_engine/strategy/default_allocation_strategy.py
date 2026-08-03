"""
Default allocation strategy.
"""

from app.allocation_engine.context.allocation_context import AllocationContext
from app.allocation_engine.processor.allocation_processor import (
    AllocationProcessor,
)
from app.allocation_engine.result.allocation_result import AllocationResult
from app.allocation_engine.strategy.allocation_strategy import (
    AllocationStrategy,
)


class DefaultAllocationStrategy(AllocationStrategy):
    """
    Default allocation strategy implementation.
    """

    def __init__(
        self,
        allocation_processor: AllocationProcessor,
    ) -> None:
        self._allocation_processor = allocation_processor

    def allocate(
        self,
        context: AllocationContext,
    ) -> AllocationResult:
        """
        Execute allocation.
        """

        return self._allocation_processor.process(
            context,
        )