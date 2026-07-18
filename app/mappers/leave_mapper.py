from app.models.leave import Leave
from app.schemas.leave import LeaveResponse


def to_leave_response(
    leave: Leave,
) -> LeaveResponse:
    """
    Convert Leave model to LeaveResponse.
    """

    return LeaveResponse(
        leave_id=leave.leave_id,
        employee_id=leave.employee_id,
        leave_type=leave.leave_type,
        leave_date=leave.leave_date,
        reason=leave.reason,
        status=leave.status,
        approved_by=leave.approved_by,
        remarks=leave.remarks,
        created_at=leave.created_at,
        updated_at=leave.updated_at,
    )