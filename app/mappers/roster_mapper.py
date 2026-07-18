from app.models.roster import Roster
from app.models.roster_assignment import RosterAssignment
from app.schemas.roster import (
    RosterResponse,
    AssignmentResponse,
)


def to_roster_response(
    roster: Roster,
) -> RosterResponse:
    """
    Convert a Roster ORM model to RosterResponse.
    """

    return RosterResponse(
        roster_id=roster.roster_id,
        shift_id=roster.shift_id,
        roster_date=roster.roster_date,
        status=roster.status,
        version=roster.version,
        remarks=roster.remarks,
        created_at=roster.created_at,
        updated_at=roster.updated_at,
        published_at=roster.published_at,
        locked_at=roster.locked_at,
        completed_at=roster.completed_at,
    )


def to_assignment_response(
    assignment: RosterAssignment,
) -> AssignmentResponse:
    """
    Convert a RosterAssignment ORM model to AssignmentResponse.
    """

    return AssignmentResponse(
        assignment_id=assignment.assignment_id,
        roster_id=assignment.roster_id,
        employee_id=assignment.employee_id,
        status=assignment.status,
        assigned_at=assignment.assigned_at,
        assigned_by=assignment.assigned_by,
        remarks=assignment.remarks,
        check_in=assignment.check_in,
        check_out=assignment.check_out,
        worked_hours=assignment.worked_hours,
        overtime_hours=assignment.overtime_hours,
        replacement_for=assignment.replacement_for,
    )