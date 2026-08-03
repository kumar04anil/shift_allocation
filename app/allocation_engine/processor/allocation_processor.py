"""
Core allocation processor.
"""

from app.allocation_engine.allocator import manager_allocator
from app.allocation_engine.allocator.shift_Incharge_allocator import ShiftInchargeAllocator
from app.allocation_engine.context.allocation_context import AllocationContext
from app.allocation_engine.result.allocation_result import AllocationResult
from app.allocation_engine.builder.allocation_result_builder import (
    AllocationResultBuilder,
)
from app.allocation_engine.allocator.manager_allocator import (
    ManagerAllocator,
)


class AllocationProcessor:
    """
    Executes the complete allocation workflow.
    """

    def __init__(
    self,
        manager_allocator: ManagerAllocator,
        shift_incharge_allocator: ShiftInchargeAllocator,
    ) -> None:
        self._manager_allocator = manager_allocator
        self._shift_incharge_allocator = shift_incharge_allocator

    def process(
        self,
        context: AllocationContext,
    ) -> AllocationResult:
        """
        Execute allocation process.
        """

        self._manager_allocator.allocate(context,)

        self._shift_incharge_allocator.allocate(context)

        self._allocate_employees(context)

        self._allocate_week_offs(context)

        self._adjust_leave(context)

        self._resolve_conflicts(context)

        return AllocationResultBuilder.build_success_result(
            context=context,
        )


    def _allocate_employees(
        self,
        context: AllocationContext,
    ) -> None:
        pass

    def _allocate_week_offs(
        self,
        context: AllocationContext,
    ) -> None:
        pass

    def _adjust_leave(
        self,
        context: AllocationContext,
    ) -> None:
        pass

    def _resolve_conflicts(
        self,
        context: AllocationContext,
    ) -> None:
        pass