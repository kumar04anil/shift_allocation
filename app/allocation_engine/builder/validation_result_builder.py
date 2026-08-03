"""
Builder for ValidationResult.
"""

from app.allocation_engine.result.validation_result import ValidationResult


class ValidationResultBuilder:

    @staticmethod
    def build(
        errors: list[str] | None = None,
        warnings: list[str] | None = None,
    ) -> ValidationResult:

        errors = errors or []
        warnings = warnings or []

        return ValidationResult(
            success=len(errors) == 0,
            failed_rules=errors,
            messages=warnings,
        )