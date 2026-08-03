"""
Allocation Engine.
"""

from app.allocation_engine.context.allocation_context import AllocationContext
from app.allocation_engine.result.allocation_result import AllocationResult
from app.allocation_engine.result.validation_result import ValidationResult
from app.allocation_engine.validators.validation_pipeline import (
    ValidationPipeline,
)
from app.allocation_engine.strategy.allocation_strategy import (
    AllocationStrategy,
)
from app.allocation_engine.builder.allocation_result_builder import (
    AllocationResultBuilder,
)


class AllocationEngine:
    """
    Executes allocation workflow.
    """

    def __init__(
        self,
        validation_pipeline: ValidationPipeline,
        allocation_strategy: AllocationStrategy,
    ) -> None:
        self._validation_pipeline = validation_pipeline
        self._allocation_strategy = allocation_strategy

    def allocate(
        self,
        context: AllocationContext,
    ) -> AllocationResult:
        """
        Execute allocation.
        """

        validation_result: ValidationResult = (
            self._validation_pipeline.validate(
                context,
            )
        )

        if not validation_result.success:
            return AllocationResultBuilder.build_validation_failed_result(
                validation_result=validation_result,
            )

        return self._allocation_strategy.allocate(
            context,
        )