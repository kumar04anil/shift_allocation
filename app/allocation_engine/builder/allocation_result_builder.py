"""
Builder for AllocationResult.
"""

from time import perf_counter

from app.allocation_engine.context.allocation_context import AllocationContext
from app.allocation_engine.result.allocation_result import AllocationResult
from app.allocation_engine.result.validation_result import ValidationResult


class AllocationResultBuilder:
    """
    Builds AllocationResult objects.
    """

    @staticmethod
    def build_success_result(
        context: AllocationContext,
    ) -> AllocationResult:
        """
        Build successful allocation result.
        """

        execution_time = int(
            (
                perf_counter()
                - context.execution_started_at.timestamp()
            )
            * 1000
        )

        return AllocationResult(
            success=True,
            validation_result=ValidationResult(),
            assignments=context.existing_assignments,
            total_assignments=len(
                context.existing_assignments
            ),
            execution_time_ms=execution_time,
        )

    @staticmethod
    def build_validation_failed_result(
        validation_result: ValidationResult,
    ) -> AllocationResult:
        """
        Build validation failed result.
        """

        return AllocationResult(
            success=False,
            validation_result=validation_result,
            assignments=[],
            total_assignments=0,
            execution_time_ms=0,
        )