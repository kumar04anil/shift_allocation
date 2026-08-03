"""
Common helper methods for validators.
"""

from app.allocation_engine.result.validation_error import ValidationError
from app.allocation_engine.util.validation_error_codes import ValidationErrorCode


class BaseValidationHelper:
    """
    Shared helper methods used by all validators.
    """

    @staticmethod
    def build_error(
        *,
        code: ValidationErrorCode,
        validator: str,
        module: str,
        message: str,
        entity_id: str | None = None,
        field: str | None = None,
        suggestion: str | None = None,
    ) -> ValidationError:

        return ValidationError(
            code=code,
            validator=validator,
            module=module,
            entity_id=entity_id,
            field=field,
            message=message,
            suggestion=suggestion,
        )