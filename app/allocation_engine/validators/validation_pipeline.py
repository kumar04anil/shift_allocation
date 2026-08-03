"""
Validation pipeline for Allocation Engine.
"""

from app.allocation_engine.context.allocation_context import (
    AllocationContext,
)
from app.allocation_engine.result.validation_result import (
    ValidationResult,
)
from app.allocation_engine.validators.allocation_validator import (
    AllocationValidator,
)


class ValidationPipeline:
    """
    Executes all validators and merges their results.
    """

    def __init__(
        self,
        validators: list[AllocationValidator],
    ) -> None:
        self._validators = validators

    def validate(
        self,
        context: AllocationContext,
    ) -> ValidationResult:
        """
        Execute all validators.
        """

        result = ValidationResult()

        for validator in self._validators:

            result.merge(
                validator.validate(
                    context,
                )
            )

        return result