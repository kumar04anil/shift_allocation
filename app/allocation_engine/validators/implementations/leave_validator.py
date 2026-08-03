"""
Leave validator for Allocation Engine.
"""

from app.allocation_engine.context.allocation_context import AllocationContext
from app.allocation_engine.context.leave_context import LeaveContext
from app.allocation_engine.result.validation_error import ValidationError
from app.allocation_engine.result.validation_warning import ValidationWarning
from app.allocation_engine.result.validation_result import ValidationResult
from app.allocation_engine.util import validation_error_codes
from app.allocation_engine.util.validation_module import ValidationModule
from app.allocation_engine.validators.allocation_validator import AllocationValidator
from app.allocation_engine.validators.base_validation_helper import (
    BaseValidationHelper,
)


class LeaveValidator(
    AllocationValidator,
    BaseValidationHelper,
):
    """
    Validates leave records before allocation.
    """

    MODULE = ValidationModule.LEAVE

    @property
    def validator_name(self) -> str:
        return self.__class__.__name__

    def validate(
        self,
        context: AllocationContext,
    ) -> ValidationResult:

        errors: list[ValidationError] = []
        warnings: list[ValidationWarning] = []

        for leave_context in context.approved_leaves:
            self._validate_leave(
                leave_context,
                errors,
                warnings,
            )

        return self.build_validation_result(
            errors=errors,
            warnings=warnings,
        )

    def _validate_leave(
        self,
        leave_context: LeaveContext,
        errors: list[ValidationError],
        warnings: list[ValidationWarning],
    ) -> None:

        self._validate_leave_exists(
            leave_context,
            errors,
        )

        if leave_context.leave is None:
            return

        self._validate_employee(
            leave_context,
            errors,
        )

        self._validate_leave_date(
            leave_context,
            errors,
        )

        self._validate_leave_status(
            leave_context,
            errors,
        )

    def _validate_leave_exists(
        self,
        leave_context: LeaveContext,
        errors: list[ValidationError],
    ) -> None:

        if leave_context.leave is not None:
            return

        errors.append(
            self.build_error(
                code=validation_error_codes.LEAVE_NOT_FOUND,
                validator=self.validator_name,
                module=self.MODULE,
                message="Leave record not found.",
                suggestion="Verify leave master.",
            )
        )

    def _validate_employee(
        self,
        leave_context: LeaveContext,
        errors: list[ValidationError],
    ) -> None:

        if leave_context.leave.employee_id:
            return

        errors.append(
            self.build_error(
                code=validation_error_codes.LEAVE_EMPLOYEE_MISSING,
                validator=self.validator_name,
                module=self.MODULE,
                entity_id=leave_context.leave.leave_id,
                field="employee_id",
                message="Employee is missing in leave record.",
            )
        )

    def _validate_leave_date(
        self,
        leave_context: LeaveContext,
        errors: list[ValidationError],
    ) -> None:

        if leave_context.leave.leave_date:
            return

        errors.append(
            self.build_error(
                code=validation_error_codes.LEAVE_DATE_MISSING,
                validator=self.validator_name,
                module=self.MODULE,
                entity_id=leave_context.leave.leave_id,
                field="leave_date",
                message="Leave date is missing.",
            )
        )

    def _validate_leave_status(
        self,
        leave_context: LeaveContext,
        errors: list[ValidationError],
    ) -> None:

        if leave_context.leave.status:
            return

        errors.append(
            self.build_error(
                code=validation_error_codes.LEAVE_STATUS_MISSING,
                validator=self.validator_name,
                module=self.MODULE,
                entity_id=leave_context.leave.leave_id,
                field="status",
                message="Leave status is missing.",
            )
        )