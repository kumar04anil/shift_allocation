"""
Assignment Builder.
"""

from uuid import uuid4

from app.models.roster_assignment import RosterAssignment


class AssignmentBuilder:
    """
    Builds roster assignments.
    """

    @staticmethod
    def build(
        roster_id: str,
        employee_id: str,
        shift_id: str,
        assignment_date,
        is_leave: bool = False,
        is_week_off: bool = False,
        remarks: str | None = None,
    ) -> RosterAssignment:
        """
        Build one roster assignment.
        """

        return RosterAssignment(
            assignment_id=f"RA-{uuid4().hex[:8].upper()}",
            roster_id=roster_id,
            employee_id=employee_id,
            shift_id=shift_id,
            assignment_date=assignment_date,
            is_leave=is_leave,
            is_week_off=is_week_off,
            remarks=remarks,
        )