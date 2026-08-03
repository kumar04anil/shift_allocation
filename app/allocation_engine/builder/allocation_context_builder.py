"""
Builds AllocationContext from database entities.
"""

from app.allocation_engine.context.allocation_context import AllocationContext
from app.allocation_engine.context.employee_context import EmployeeContext
from app.allocation_engine.context.roster_context import RosterContext
from app.allocation_engine.context.shift_context import ShiftContext
from app.allocation_engine.repository.allocation_repository import (
    AllocationRepository,
)
from app.allocation_engine.context.leave_context import (
    LeaveContext,
)


class AllocationContextBuilder:
    """
    Builds AllocationContext used by Allocation Engine.
    """

    def __init__(
        self,
        repository: AllocationRepository,
    ) -> None:
        self._repository = repository

    def build(
        self,
        roster_id: int,
    ) -> AllocationContext:
        """
        Load all runtime data required by Allocation Engine.
        """

        roster = self._repository.get_roster(
            roster_id,
        )

        if roster is None:
            raise ValueError(
                f"Roster {roster_id} not found."
            )

        shift = self._repository.get_shift(
            roster.shift_id,
        )

        employees = self._repository.get_active_employees()

        approved_leaves = (
            self._repository.get_leave_records(
               roster.roster_date,
            )
        ) 

        leave_contexts = [
            LeaveContext(
                leave=leave,
            )
            for leave in approved_leaves
        ]

        existing_assignments = (
            self._repository.get_existing_assignments(
                roster.roster_id,
            )
        )

        return AllocationContext(
            roster=self._build_roster_context(
                roster,
            ),
            employees=[
                self._build_employee_context(employee)
                for employee in employees
            ],
            shifts=[
                self._build_shift_context(shift)
            ],
            leaves=leave_contexts,
            existing_assignments=existing_assignments,
        )

    def _build_roster_context(
        self,
        roster,
    ) -> RosterContext:

        return RosterContext(
            roster=roster,
        )

    def _build_employee_context(
        self,
        employee,
    ) -> EmployeeContext:

        return EmployeeContext(
            employee=employee,
            is_manager=employee.is_manager,
            employee_rank=employee.employee_rank,
        )

    def _build_shift_context(
        self,
        shift,
    ) -> ShiftContext:

        return ShiftContext(
            shift=shift,
            minimum_staff=shift.minimum_staff,
            required_managers=1,
            required_shift_incharges=1,
        )