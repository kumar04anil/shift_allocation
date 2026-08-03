"""
Validation result returned by validators and the validation pipeline.
"""

from pydantic import BaseModel, ConfigDict, Field

from app.allocation_engine.result.validation_error import ValidationError
from app.allocation_engine.result.validation_warning import ValidationWarning


class ValidationResult(BaseModel):
    """
    Represents the outcome of allocation validation.
    """

    model_config = ConfigDict(
        validate_assignment=True,
    )

    success: bool = True

    errors: list[ValidationError] = Field(
        default_factory=list,
    )

    warnings: list[ValidationWarning] = Field(
        default_factory=list,
    )

    def add_error(
        self,
        error: ValidationError,
    ) -> None:
        """
        Add a blocking validation error.
        """
        self.success = False
        self.errors.append(error)

    def add_warning(
        self,
        warning: ValidationWarning,
    ) -> None:
        """
        Add a non-blocking validation warning.
        """
        self.warnings.append(warning)

    @property
    def has_errors(self) -> bool:
        """
        Returns True if validation has blocking errors.
        """
        return len(self.errors) > 0

    @property
    def has_warnings(self) -> bool:
        """
        Returns True if validation has warnings.
        """
        return len(self.warnings) > 0
    

    def merge(
        self,
        other: "ValidationResult",
    ) -> None:
        """
        Merge another ValidationResult into this one.
        """

        self.errors.extend(
            other.errors,
        )

        self.warnings.extend(
            other.warnings,
        )

        self.success = (
            len(self.errors) == 0
        )