from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.mappers.roster_assignment_mapper import (
    to_roster_assignment_response,
)
from app.models.roster_assignment import RosterAssignment
from app.repositories import (
    roster_assignment_repository,
    roster_repository,
    employee_repository,
    shift_repository,
)
from app.schemas.roster_assignment import (
    CreateRosterAssignmentRequest,
    UpdateRosterAssignmentRequest,
    RosterAssignmentListResponse,
    RosterAssignmentResponse,
)
from app.services import business_id_service
from app.utils.id_generator import generate_assignment_id


# ==========================================================
# CREATE
# ==========================================================

def create_assignment(
    db: Session,
    request: CreateRosterAssignmentRequest,
) -> RosterAssignmentResponse:

    # ----------------------------------------------------
    # Validate Roster
    # ----------------------------------------------------

    roster = roster_repository.get_by_id(
        db=db,
        roster_id=request.roster_id,
    )

    if roster is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Roster '{request.roster_id}' not found.",
        )

    # ----------------------------------------------------
    # Validate Employee
    # ----------------------------------------------------

    employee = employee_repository.get_by_employee_id(
        db=db,
        employee_id=request.employee_id,
    )

    if employee is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Employee '{request.employee_id}' not found.",
        )

    # ----------------------------------------------------
    # Validate Shift
    # ----------------------------------------------------

    shift = shift_repository.get_by_id(
        db=db,
        shift_id=request.shift_id,
    )

    if shift is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Shift '{request.shift_id}' not found.",
        )

    # ----------------------------------------------------
    # Duplicate Assignment Validation
    # ----------------------------------------------------

    existing_assignment = (
        roster_assignment_repository.get_by_roster_and_employee(
            db=db,
            roster_id=request.roster_id,
            employee_id=request.employee_id,
        )
    )

    if existing_assignment:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=(
                f"Employee '{request.employee_id}' "
                f"is already assigned to roster "
                f"'{request.roster_id}'."
            ),
        )

    # ----------------------------------------------------
    # Validate Shift belongs to Roster
    # ----------------------------------------------------

    if roster.shift_id != request.shift_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=(
                f"Shift '{request.shift_id}' "
                f"does not belong to roster "
                f"'{request.roster_id}'."
            ),
        )

    # ----------------------------------------------------
    # Validate Assignment Date
    # ----------------------------------------------------

    if roster.roster_date != request.assignment_date:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=(
                f"Assignment date '{request.assignment_date}' "
                f"must match roster date "
                f"'{roster.roster_date}'."
            ),
        )

    # ----------------------------------------------------
    # Generate Assignment Business ID
    # ----------------------------------------------------

    assignment_sequence = business_id_service.get_next_sequence(
        db=db,
        sequence_name="ROSTER_ASSIGNMENT",
        prefix="RAS",
    )

    assignment_id = generate_assignment_id(
        prefix="RAS",
        sequence=assignment_sequence,
    )

    assignment = RosterAssignment(
        assignment_id=assignment_id,
        roster_id=request.roster_id,
        employee_id=request.employee_id,
        shift_id=request.shift_id,
        assignment_date=request.assignment_date,
        is_leave=request.is_leave,
        is_week_off=request.is_week_off,
        remarks=request.remarks,
    )

    try:
        roster_assignment_repository.create(
            db=db,
            assignment=assignment,
        )

        db.commit()
        db.refresh(assignment)

        return to_roster_assignment_response(
            assignment,
        )

    except Exception:
        db.rollback()
        raise


# ==========================================================
# LIST
# ==========================================================

def get_assignments(
    db: Session,
    page: int,
    page_size: int,
    search: str | None,
    sort_by: str = "assignment_date",
    sort_order: str = "asc",
) -> RosterAssignmentListResponse:

    assignments, total_records = (
        roster_assignment_repository.list_assignments(
            db=db,
            page=page,
            page_size=page_size,
            search=search,
            sort_by=sort_by,
            sort_order=sort_order,
        )
    )

    total_pages = (
        total_records + page_size - 1
    ) // page_size

    return RosterAssignmentListResponse(
        page=page,
        page_size=page_size,
        total_records=total_records,
        total_pages=total_pages,
        assignments=[
            to_roster_assignment_response(
                assignment,
            )
            for assignment in assignments
        ],
    )


# ==========================================================
# GET BY ID
# ==========================================================

def get_assignment_by_id(
    db: Session,
    assignment_id: str,
) -> RosterAssignmentResponse:

    assignment = _get_assignment_or_raise(
        db,
        assignment_id,
    )

    return to_roster_assignment_response(
        assignment,
    )


# ==========================================================
# UPDATE
# ==========================================================

def update_assignment(
    db: Session,
    assignment_id: str,
    request: UpdateRosterAssignmentRequest,
) -> RosterAssignmentResponse:

    assignment = _get_assignment_or_raise(
        db,
        assignment_id,
    )

    update_data = request.model_dump(
        exclude_unset=True,
    )

    for field, value in update_data.items():
        setattr(
            assignment,
            field,
            value,
        )

    try:
        roster_assignment_repository.update(
            db,
            assignment,
        )

        db.commit()

        db.refresh(
            assignment,
        )

        return to_roster_assignment_response(
            assignment,
        )

    except Exception:
        db.rollback()
        raise


# ==========================================================
# DELETE
# ==========================================================

def delete_assignment(
    db: Session,
    assignment_id: str,
) -> None:

    assignment = _get_assignment_or_raise(
        db,
        assignment_id,
    )

    try:
        roster_assignment_repository.delete(
            db,
            assignment,
        )

        db.commit()

    except Exception:
        db.rollback()
        raise


# ==========================================================
# PRIVATE
# ==========================================================

def _get_assignment_or_raise(
    db: Session,
    assignment_id: str,
) -> RosterAssignment:

    assignment = (
        roster_assignment_repository.get_by_assignment_id(
            db,
            assignment_id,
        )
    )

    if assignment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=(
                f"Roster Assignment "
                f"'{assignment_id}' not found."
            ),
        )

    return assignment