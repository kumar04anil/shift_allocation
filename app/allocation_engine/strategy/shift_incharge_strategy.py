"""
Shift incharge allocation.
"""


class ShiftInchargeStrategy:

    def allocate(
        self,
        context,
        current_assignments,
    ):

        assignments = current_assignments

        for shift in context.shifts:

            employees = (
                self._available_employees(
                    context,
                    shift
                )
            )

            employees.sort(
                key=lambda x: x.date_of_joining
            )

            if employees:

                assignments.append(
                    {
                        "employee_id": employees[0].employee_id,
                        "shift_id": shift.id,
                        "role": "SHIFT_INCHARGE",
                    }
                )

        return assignments