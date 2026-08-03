"""
Shift validator for Allocation Engine.
"""

from app.allocation_engine.context.allocation_context import (
    AllocationContext,
)
from app.allocation_engine.context.shift_context import (
    ShiftContext,
)
from app.allocation_engine.result.validation_error import (
    ValidationError,
)
from app.allocation_engine.result.validation_warning import (
    ValidationWarning,
)
from app.allocation_engine.result.validation_result import (
    ValidationResult,
)
from app.allocation_engine.util import validation_error_codes
from app.allocation_engine.util.validation_module import (
    ValidationModule,
)
from app.allocation_engine.validators.allocation_validator import (
    AllocationValidator,
)
from app.allocation_engine.validators.base_validation_helper import (
    BaseValidationHelper,
)


class ShiftValidator(
    AllocationValidator,
    BaseValidationHelper,
):
    """
    Validates Shift Master before allocation.
    """

    MODULE = ValidationModule.SHIFT

    @property
    def validator_name(self) -> str:
        return self.__class__.__name__

    def validate(
        self,
        context: AllocationContext,
    ) -> ValidationResult:

        errors: list[ValidationError] = []

        warnings: list[ValidationWarning] = []

        for shift_context in context.shifts:

            self._validate_shift(
                shift_context,
                errors,
                warnings,
            )

        return self.build_validation_result(
            errors=errors,
            warnings=warnings,
        )

    def _validate_shift(
        self,
        shift_context: ShiftContext,
        errors: list[ValidationError],
        warnings: list[ValidationWarning],
    ) -> None:

        self._validate_shift_exists(
            shift_context,
            errors,
        )

        if shift_context.shift is None:
            return

        self._validate_shift_code(
            shift_context,
            errors,
        )

        self._validate_shift_name(
            shift_context,
            errors,
        )

        self._validate_start_time(
            shift_context,
            errors,
        )

        self._validate_end_time(
            shift_context,
            errors,
        )

        self._validate_minimum_staff(
            shift_context,
            errors,
        )

        self._validate_maximum_staff(
            shift_context,
            errors,
        )

        self._validate_handover_duration(
            shift_context,
            errors,
        )

        self._validate_shift_status(
            shift_context,
            errors,
        )

    def _validate_shift_exists(
        self,
        shift_context: ShiftContext,
        errors: list[ValidationError],
    ) -> None:

        if shift_context.shift is not None:
            return

        errors.append(
            self.build_error(
                code=validation_error_codes.SHIFT_NOT_FOUND,
                validator=self.validator_name,
                module=self.MODULE,
                message="Shift details not found.",
                suggestion="Verify Shift Master.",
            )
        )

    def _validate_shift_code(
        self,
        shift_context: ShiftContext,
        errors: list[ValidationError],
    ) -> None:

        shift = shift_context.shift

        if shift.shift_code:
            return

        errors.append(
            self.build_error(
                code=validation_error_codes.SHIFT_CODE_MISSING,
                validator=self.validator_name,
                module=self.MODULE,
                entity_id=shift.shift_id,
                field="shift_code",
                message="Shift code is missing.",
                suggestion="Update Shift Master.",
            )
        )

    def _validate_shift_name(
        self,
        shift_context: ShiftContext,
        errors: list[ValidationError],
    ) -> None:

        shift = shift_context.shift

        if shift.shift_name and shift.shift_name.strip():
            return

        errors.append(
            self.build_error(
                code=validation_error_codes.SHIFT_NAME_MISSING,
                validator=self.validator_name,
                module=self.MODULE,
                entity_id=shift.shift_code,
                field="shift_name",
                message="Shift name is missing.",
                suggestion="Update Shift Master.",
            )
        )

    def _validate_start_time(
        self,
        shift_context: ShiftContext,
        errors: list[ValidationError],
    ) -> None:

        if shift_context.shift.start_time:
            return

        errors.append(
            self.build_error(
                code=validation_error_codes.SHIFT_START_TIME_MISSING,
                validator=self.validator_name,
                module=self.MODULE,
                entity_id=shift_context.shift.shift_code,
                field="start_time",
                message="Shift start time is missing.",
            )
        )

    def _validate_end_time(
        self,
        shift_context: ShiftContext,
        errors: list[ValidationError],
    ) -> None:

        if shift_context.shift.end_time:
            return

        errors.append(
            self.build_error(
                code=validation_error_codes.SHIFT_END_TIME_MISSING,
                validator=self.validator_name,
                module=self.MODULE,
                entity_id=shift_context.shift.shift_code,
                field="end_time",
                message="Shift end time is missing.",
            )
        )

    def _validate_minimum_staff(
        self,
        shift_context: ShiftContext,
        errors: list[ValidationError],
    ) -> None:

        if shift_context.shift.minimum_staff > 0:
            return

        errors.append(
            self.build_error(
                code=validation_error_codes.INVALID_MINIMUM_STAFF,
                validator=self.validator_name,
                module=self.MODULE,
                entity_id=shift_context.shift.shift_code,
                field="minimum_staff",
                message="Minimum staff should be greater than zero.",
            )
        )

    def _validate_maximum_staff(
        self,
        shift_context: ShiftContext,
        errors: list[ValidationError],
    ) -> None:

        shift = shift_context.shift

        if shift.maximum_staff >= shift.minimum_staff:
            return

        errors.append(
            self.build_error(
                code=validation_error_codes.INVALID_MAXIMUM_STAFF,
                validator=self.validator_name,
                module=self.MODULE,
                entity_id=shift.shift_code,
                field="maximum_staff",
                message="Maximum staff cannot be less than minimum staff.",
            )
        )

    def _validate_handover_duration(
        self,
        shift_context: ShiftContext,
        errors: list[ValidationError],
    ) -> None:

        if shift_context.shift.handover_duration_minutes >= 0:
            return

        errors.append(
            self.build_error(
                code=validation_error_codes.INVALID_HANDOVER_DURATION,
                validator=self.validator_name,
                module=self.MODULE,
                entity_id=shift_context.shift.shift_code,
                field="handover_duration_minutes",
                message="Invalid handover duration.",
            )
        )

    def _validate_shift_status(
        self,
        shift_context: ShiftContext,
        errors: list[ValidationError],
    ) -> None:

        if shift_context.shift.active:
            return

        errors.append(
            self.build_error(
                code=validation_error_codes.SHIFT_INACTIVE,
                validator=self.validator_name,
                module=self.MODULE,
                entity_id=shift_context.shift.shift_code,
                field="active",
                message="Shift is inactive.",
            )
        )