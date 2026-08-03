"""
Facade for Allocation Engine.
"""

from app.allocation_engine.builder.allocation_context_builder import (
    AllocationContextBuilder,
)
from app.allocation_engine.context.allocation_context import (
    AllocationContext,
)
from app.allocation_engine.dto.allocation_request import (
    AllocationRequest,
)
from app.allocation_engine.dto.allocation_response import (
    AllocationResponse,
)
from app.allocation_engine.engine.allocation_engine import (
    AllocationEngine,
)


class AllocationEngineFacade:
    """
    Entry point for Allocation Engine.
    """

    def __init__(
        self,
        context_builder: AllocationContextBuilder,
        allocation_engine: AllocationEngine,
    ) -> None:
        self._context_builder = context_builder
        self._allocation_engine = allocation_engine

    def allocate(
        self,
        request: AllocationRequest,
    ) -> AllocationResponse:
        """
        Execute allocation.
        """

        context: AllocationContext = (
            self._context_builder.build(
                request.roster_id,
            )
        )

        result = self._allocation_engine.allocate(
            context,
        )

        return AllocationResponse(
            result=result,
        )