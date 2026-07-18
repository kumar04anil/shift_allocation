from datetime import date

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.mappers.leave_mapper import to_leave_response
from app.models.leave import Leave
from app.repositories import (
    employee_repository,
    leave_repository,
)
from app.schemas.leave import (
    CreateLeaveRequest,
    UpdateLeaveRequest,
    LeaveResponse,
    LeaveListResponse,
)
from app.services import business_id_service
from app.utils.id_generator import generate_leave_id

def _get_leave_or_raise(
    db: Session,
    leave_id: str,
) -> Leave:

    leave = leave_repository.get_by_leave_id(
        db=db,
        leave_id=leave_id,
    )

    if leave is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Leave '{leave_id}' not found.",
        )

    return leave

def _get_employee_or_raise(
    db: Session,
    employee_id: str,
):

    employee = employee_repository.get_by_employee_id(
        db=db,
        employee_id=employee_id,
    )

    if employee is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Employee '{employee_id}' not found.",
        )

    return employee

def _validate_duplicate_leave(
    db: Session,
    employee_id: str,
    leave_date: date,
):

    existing_leave = (
        leave_repository.get_by_employee_and_date(
            db=db,
            employee_id=employee_id,
            leave_date=leave_date,
        )
    )

    if existing_leave:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=(
                f"Leave already exists for employee "
                f"'{employee_id}' on '{leave_date}'."
            ),
        )
    
def _validate_joining_date(
    employee,
    leave_date: date,
):

    if leave_date < employee.date_of_joining:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=(
                "Leave date cannot be before "
                "employee joining date."
            ),
        )
    
def _validate_status_transition(
    current_status: str,
    new_status: str,
):

    if current_status == new_status:
        return

    allowed = {
        "PENDING": {
            "APPROVED",
            "REJECTED",
        },
        "APPROVED": set(),
        "REJECTED": set(),
    }

    if new_status not in allowed[current_status]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=(
                f"Invalid status transition "
                f"from '{current_status}' "
                f"to '{new_status}'."
            ),
        )
    

def create_leave(
    db: Session,
    request: CreateLeaveRequest,
) -> LeaveResponse:
    """
    Apply leave for an employee.
    """

    employee = _get_employee_or_raise(
        db=db,
        employee_id=request.employee_id,
    )

    _validate_duplicate_leave(
        db=db,
        employee_id=request.employee_id,
        leave_date=request.leave_date,
    )

    _validate_joining_date(
        employee=employee,
        leave_date=request.leave_date,
    )

    # ----------------------------------------------------
    # Generate Business ID
    # ----------------------------------------------------

    leave_sequence = business_id_service.get_next_sequence(
        db=db,
        sequence_name="LEAVE",
        prefix="LEV",
    )

    leave_id = generate_leave_id(
        prefix="LEV",
        sequence=leave_sequence,
    )

    leave = Leave(
        leave_id=leave_id,
        employee_id=request.employee_id,
        leave_type=request.leave_type,
        leave_date=request.leave_date,
        reason=request.reason,
        status="PENDING",
    )

    try:

        leave_repository.create(
            db=db,
            leave=leave,
        )

        db.commit()

        db.refresh(
            leave,
        )

        return to_leave_response(
            leave,
        )

    except Exception:
        db.rollback()
        raise

def get_leave(
    db: Session,
    leave_id: str,
) -> LeaveResponse:
    """
    Get leave by leave ID.
    """

    leave = _get_leave_or_raise(
        db=db,
        leave_id=leave_id,
    )

    return to_leave_response(
        leave,
    )

def list_leaves(
    db: Session,
) -> LeaveListResponse:
    """
    List all leaves.
    """

    leaves = leave_repository.list_leaves(
        db=db,
    )

    leave_responses = [
        to_leave_response(
            leave,
        )
        for leave in leaves
    ]

    return LeaveListResponse(
        page=1,
        page_size=len(leave_responses),
        total_records=len(leave_responses),
        total_pages=1,
        leaves=leave_responses,
    )

def update_leave(
    db: Session,
    leave_id: str,
    request: UpdateLeaveRequest,
) -> LeaveResponse:
    """
    Update leave.
    """

    leave = _get_leave_or_raise(
        db=db,
        leave_id=leave_id,
    )

    if request.status:
        _validate_status_transition(
            current_status=leave.status,
            new_status=request.status,
        )

        leave.status = request.status

    if request.leave_type is not None:
        leave.leave_type = request.leave_type

    if request.leave_date is not None:
        leave.leave_date = request.leave_date

    if request.reason is not None:
        leave.reason = request.reason

    if request.approved_by is not None:
        leave.approved_by = request.approved_by

    if request.remarks is not None:
        leave.remarks = request.remarks

    try:

        leave_repository.update(
            db=db,
            leave=leave,
        )

        db.commit()

        db.refresh(
            leave,
        )

        return to_leave_response(
            leave,
        )

    except Exception:
        db.rollback()
        raise

def delete_leave(
    db: Session,
    leave_id: str,
) -> None:
    """
    Delete leave.
    """

    leave = _get_leave_or_raise(
        db=db,
        leave_id=leave_id,
    )

    try:

        leave_repository.delete(
            db=db,
            leave=leave,
        )

        db.commit()

    except Exception:
        db.rollback()
        raise