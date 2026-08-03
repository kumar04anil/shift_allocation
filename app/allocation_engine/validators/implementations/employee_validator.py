"""
Employee validator for Allocation Engine.
"""

from app.allocation_engine.context.allocation_context import (
    AllocationContext,
)
from app.allocation_engine.context.employee_context import (
    EmployeeContext,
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


class EmployeeValidator(
    AllocationValidator,
    BaseValidationHelper,
):
    """
    Validates employee master data before allocation.
    """

    MODULE = ValidationModule.EMPLOYEE

    @property
    def validator_name(self) -> str:
        return self.__class__.__name__

    def validate(
        self,
        context: AllocationContext,
    ) -> ValidationResult:
        """
        Validate all employees.
        """

        errors: list[ValidationError] = []

        warnings: list[ValidationWarning] = []

        for employee_context in context.employees:

            self._validate_employee(
                employee_context,
                errors,
                warnings,
            )

        return self.build_validation_result(
            errors=errors,
            warnings=warnings,
        )

    def _validate_employee(
        self,
        employee_context: EmployeeContext,
        errors: list[ValidationError],
        warnings: list[ValidationWarning],
    ) -> None:
        """
        Validate one employee.
        """

        self._validate_employee_exists(
            employee_context,
            errors,
        )

        if employee_context.employee is None:
            return

        self._validate_employee_id(
            employee_context,
            errors,
        )

        self._validate_employee_name(
            employee_context,
            errors,
        )

        self._validate_department(
            employee_context,
            errors,
        )

        self._validate_designation(
            employee_context,
            errors,
        )

        self._validate_employee_rank(
            employee_context,
            errors,
        )

        self._validate_employee_status(
            employee_context,
            errors,
        )

    def _validate_employee_exists(
        self,
        employee_context: EmployeeContext,
        errors: list[ValidationError],
    ) -> None:
        """
        Validate employee object exists.
        """

        if employee_context.employee is not None:
            return

        errors.append(
            self.build_error(
                code=validation_error_codes.EMPLOYEE_NOT_FOUND,
                validator=self.validator_name,
                module=self.MODULE,
                message="Employee details not found.",
                suggestion="Verify employee master data.",
            )
        )

    def _validate_employee_id(
        self,
        employee_context: EmployeeContext,
        errors: list[ValidationError],
    ) -> None:
        """
        Validate employee code.
        """

        employee = employee_context.employee

        if employee.employee_code:
            return

        errors.append(
            self.build_error(
                code=validation_error_codes.EMPLOYEE_ID_MISSING,
                validator=self.validator_name,
                module=self.MODULE,
                entity_id=str(employee.id)
                if employee.id
                else None,
                field="employee_code",
                message="Employee code is missing.",
                suggestion="Update employee code in Employee Master.",
            )
        )

    def _validate_employee_name(
        self,
        employee_context: EmployeeContext,
        errors: list[ValidationError],
    ) -> None:
        """
        Validate employee name.
        """

        employee = employee_context.employee

        if employee.employee_name and employee.employee_name.strip():
            return

        errors.append(
            self.build_error(
                code=validation_error_codes.EMPLOYEE_NAME_MISSING,
                validator=self.validator_name,
                module=self.MODULE,
                entity_id=employee.employee_code,
                field="employee_name",
                message="Employee name is missing.",
                suggestion="Update employee name in Employee Master.",
            )
        )

    def _validate_department(
        self,
        employee_context: EmployeeContext,
        errors: list[ValidationError],
    ) -> None:
        """
        Validate employee department.
        """

        employee = employee_context.employee

        if employee.department and employee.department.strip():
            return

        errors.append(
            self.build_error(
                code=validation_error_codes.DEPARTMENT_MISSING,
                validator=self.validator_name,
                module=self.MODULE,
                entity_id=employee.employee_code,
                field="department",
                message="Employee department is missing.",
                suggestion="Assign a department in Employee Master.",
            )
        )

    def _validate_designation(
        self,
        employee_context: EmployeeContext,
        errors: list[ValidationError],
    ) -> None:
        """
        Validate employee designation.
        """

        employee = employee_context.employee

        if employee.designation and employee.designation.strip():
            return

        errors.append(
            self.build_error(
                code=validation_error_codes.DESIGNATION_MISSING,
                validator=self.validator_name,
                module=self.MODULE,
                entity_id=employee.employee_code,
                field="designation",
                message="Employee designation is missing.",
                suggestion="Assign a designation in Employee Master.",
            )
        )

    def _validate_employee_rank(
        self,
        employee_context: EmployeeContext,
        errors: list[ValidationError],
    ) -> None:
        """
        Validate employee rank.
        """

        employee = employee_context.employee

        if employee.employee_rank:
            return

        errors.append(
            self.build_error(
                code=validation_error_codes.EMPLOYEE_RANK_MISSING,
                validator=self.validator_name,
                module=self.MODULE,
                entity_id=employee.employee_code,
                field="employee_rank",
                message="Employee rank is missing.",
                suggestion="Assign employee rank.",
            )
        )

    def _validate_employee_status(
        self,
        employee_context: EmployeeContext,
        errors: list[ValidationError],
    ) -> None:
        """
        Validate employee active status.
        """

        employee = employee_context.employee

        if employee.active:
            return

        errors.append(
            self.build_error(
                code=validation_error_codes.EMPLOYEE_INACTIVE,
                validator=self.validator_name,
                module=self.MODULE,
                entity_id=employee.employee_code,
                field="active",
                message="Employee is inactive.",
                suggestion="Activate employee before roster allocation.",
            )
        )