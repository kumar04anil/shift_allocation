"""
Manager Allocator.
"""

from app.allocation_engine.builder.assignment_builder import AssignmentBuilder
from app.allocation_engine.context.allocation_context import AllocationContext
from app.models.roster_assignment import RosterAssignment


class ManagerAllocator:
    """
    Allocates managers to shifts.
    """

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

        available_managers = self._get_available_managers(
            context,
        )

        if not available_managers:
            return

        manager = available_managers[0]

        #
        # Runtime allocation state
        #

        manager.is_allocated = True
        manager.allocated_shift_id = (
            shift_context.shift.shift_id
        )
        manager.allocated_date = (
            context.roster.allocation_date
        )

        context.allocated_employees.append(
            manager,
        )

        #
        # Shift statistics
        #

        shift_context.allocated_managers += 1
        shift_context.allocated_staff += 1

        #
        # Temporary assignment generation
        #
        # Later this will move into AssignmentBuilder
        #

        assignment: RosterAssignment = AssignmentBuilder.build(
            roster_id=context.roster.roster.roster_id,
            employee_id=manager.employee.employee_id,
            shift_id=shift_context.shift.shift_id,
            assignment_date=context.roster.allocation_date,
        )

        context.existing_assignments.append(
            assignment,
        )

    def _get_available_managers(
        self,
        context: AllocationContext,
    ) -> list:

        return [
            employee_context
            for employee_context in context.employees
            if employee_context.is_manager
            and not employee_context.is_allocated
            and not employee_context.is_on_leave
            and not employee_context.is_week_off
        ]