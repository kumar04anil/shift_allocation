from app.models.roster import Roster
from app.models.roster_assignment import RosterAssignment
from app.schemas.roster_assignment import RosterAssignmentResponse


def to_roster_assignment_response(
    assignment: RosterAssignment,
) -> RosterAssignmentResponse:

    return RosterAssignmentResponse(
        assignment_id=assignment.assignment_id,
        roster_id=assignment.roster_id,
        employee_id=assignment.employee_id,
        shift_id=assignment.shift_id,
        assignment_date=assignment.assignment_date,
        is_leave=assignment.is_leave,
        is_week_off=assignment.is_week_off,
        remarks=assignment.remarks,
        created_at=assignment.created_at,
        updated_at=assignment.updated_at,
    )