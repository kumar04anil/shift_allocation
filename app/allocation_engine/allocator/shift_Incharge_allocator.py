"""
Shift Incharge Allocator.
"""

from app.allocation_engine.builder.assignment_builder import AssignmentBuilder
from app.allocation_engine.context.allocation_context import AllocationContext
from app.enums.employee_rank import EmployeeRank
from app.models.roster_assignment import RosterAssignment
from app.allocation_engine.policy.policy_service import PolicyService


class ShiftInchargeAllocator:
    """
    Allocates Shift Incharge(s).
    """

    PolicyService.can_be_shift_incharge(
        employee.employee_rank,
    )

    def allocate(
        self,
        context: AllocationContext,
    ) -> None:

        for shift_context in context.shifts:
            self._allocate_for_shift(
                shift_context,
                context,
            )

    def _allocate_for_shift(
        self,
        shift_context,
        context: AllocationContext,
    ) -> None:

        candidates = self._get_candidates(
            context,
        )

        if not candidates:
            return

        #
        # Oldest employee wins.
        #

        shift_incharge = min(
            candidates,
            key=lambda employee: employee.employee.date_of_joining,
        )

        shift_incharge.is_allocated = True
        shift_incharge.is_shift_incharge = True

        shift_incharge.allocated_shift_id = (
            shift_context.shift.shift_id
        )

        shift_incharge.allocated_date = (
            context.roster.allocation_date
        )

        context.allocated_employees.append(
            shift_incharge,
        )

        shift_context.allocated_shift_incharges += 1
        shift_context.allocated_staff += 1

        assignment: RosterAssignment = AssignmentBuilder.build(
            roster_id=context.roster.roster.roster_id,
            employee_id=shift_incharge.employee.employee_id,
            shift_id=shift_context.shift.shift_id,
            assignment_date=context.roster.allocation_date,
        )

        context.existing_assignments.append(
            assignment,
        )

    def _get_candidates(
        self,
        context: AllocationContext,
    ) -> list:

        candidates = [
            employee
            for employee in context.employees
            if not employee.is_manager
            and employee.employee_rank in self.ELIGIBLE_RANKS
            and not employee.is_allocated
            and not employee.is_on_leave
            and not employee.is_week_off
        ]

        candidates.sort(
            key=lambda employee: employee.employee.date_of_joining,
        )

        return candidates