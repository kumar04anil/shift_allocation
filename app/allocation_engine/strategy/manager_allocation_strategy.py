"""
Manager allocation strategy.
"""

from app.allocation_engine.result.allocation_result import AllocationResult


class ManagerAllocationStrategy:
    """
    Allocates managers into shifts.
    """

    def allocate(self, context):

        assignments = []

        managers = [
            emp
            for emp in context.employees
            if emp.is_manager
        ]

        for shift in context.shifts:

            manager = self._find_available_manager(
                managers,
                shift
            )

            if manager:
                assignments.append(
                    {
                        "employee_id": manager.employee_id,
                        "shift_id": shift.id,
                        "role": "MANAGER",
                    }
                )

        return assignments


    def _find_available_manager(
        self,
        managers,
        shift,
    ):

        for manager in managers:
            return manager

        return None