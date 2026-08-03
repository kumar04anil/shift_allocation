"""
Roster validator for Allocation Engine.
"""

from app.allocation_engine.context.allocation_context import AllocationContext
from app.allocation_engine.context.roster_context import RosterContext
from app.allocation_engine.result.validation_error import ValidationError
from app.allocation_engine.result.validation_warning import ValidationWarning
from app.allocation_engine.result.validation_result import ValidationResult
from app.allocation_engine.util import validation_error_codes
from app.allocation_engine.util.validation_module import ValidationModule
from app.allocation_engine.validators.allocation_validator import AllocationValidator
from app.allocation_engine.validators.base_validation_helper import (
    BaseValidationHelper,
)


class RosterValidator(
    AllocationValidator,
    BaseValidationHelper,
):
    """
    Validates roster before allocation.
    """

    MODULE = ValidationModule.ROSTER

    @property
    def validator_name(self) -> str:
        return self.__class__.__name__

    def validate(
        self,
        context: AllocationContext,
    ) -> ValidationResult:

        errors: list[ValidationError] = []
        warnings: list[ValidationWarning] = []

        self._validate_roster(
            context.roster,
            errors,
            warnings,
        )

        return self.build_validation_result(
            errors=errors,
            warnings=warnings,
        )

    def _validate_roster(
        self,
        roster_context: RosterContext,
        errors: list[ValidationError],
        warnings: list[ValidationWarning],
    ) -> None:

        self._validate_roster_exists(
            roster_context,
            errors,
        )

        if roster_context.roster is None:
            return

        self._validate_roster_date(
            roster_context,
            errors,
        )

        self._validate_roster_status(
            roster_context,
            errors,
        )

    def _validate_roster_exists(
        self,
        roster_context: RosterContext,
        errors: list[ValidationError],
    ) -> None:

        if roster_context.roster is not None:
            return

        errors.append(
            self.build_error(
                code=validation_error_codes.ROSTER_NOT_FOUND,
                validator=self.validator_name,
                module=self.MODULE,
                message="Roster not found.",
                suggestion="Verify roster.",
            )
        )

    def _validate_roster_date(
        self,
        roster_context: RosterContext,
        errors: list[ValidationError],
    ) -> None:

        if roster_context.allocation_date:
            return

        errors.append(
            self.build_error(
                code=validation_error_codes.ROSTER_DATE_MISSING,
                validator=self.validator_name,
                module=self.MODULE,
                entity_id=roster_context.roster.roster_id,
                field="allocation_date",
                message="Roster allocation date is missing.",
            )
        )

    def _validate_roster_status(
        self,
        roster_context: RosterContext,
        errors: list[ValidationError],
    ) -> None:

        if roster_context.status:
            return

        errors.append(
            self.build_error(
                code=validation_error_codes.ROSTER_STATUS_MISSING,
                validator=self.validator_name,
                module=self.MODULE,
                entity_id=roster_context.roster.roster_id,
                field="status",
                message="Roster status is missing.",
            )
        )