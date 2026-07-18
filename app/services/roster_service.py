from math import ceil

from fastapi import HTTPException, status
from httpx import request
from sqlalchemy.orm import Session

from app.mappers.roster_mapper import to_roster_response
from app.models import shift
from app.models.roster import Roster
from app.repositories import roster_repository, shift_repository
from app.schemas.roster import (
    CreateRosterRequest,
    UpdateRosterRequest,
    RosterResponse,
    RosterListResponse,
    CreateAssignmentRequest,
    UpdateAssignmentRequest,
    AssignmentResponse,
    AssignmentListResponse,
)
from app.services import business_id_service
from app.utils.id_generator import generate_roster_id
from app.enums.roster import RosterStatus

from app.models.roster import Roster
from app.models.roster_assignment import RosterAssignment
from app.mappers.roster_mapper import to_assignment_response
from app.repositories import employee_repository
from app.utils.id_generator import generate_assignment_id

def create_roster(
    db: Session,
    request: CreateRosterRequest,
) -> RosterResponse:
    """
    Create a new roster.
    """

    existing_roster = roster_repository.get_by_shift_and_date(
        db=db,
        shift_id=request.shift_id,
        roster_date=request.roster_date,
    )

    if existing_roster:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=(
                f"Roster already exists for shift "
                f"'{request.shift_id}' on "
                f"{request.roster_date}."
            ),
        )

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
    # Generate Business Roster ID
    # ----------------------------------------------------

    roster_sequence = business_id_service.get_next_sequence(
        db=db,
        sequence_name="ROSTER",
        prefix="RST",
    )

    roster_id = generate_roster_id(
        prefix="RST",
        sequence=roster_sequence,
    )

    roster = Roster(
        roster_id=roster_id,
        shift_id=request.shift_id,
        roster_date=request.roster_date,
        status=RosterStatus.DRAFT.value,
        version=1,
        remarks=request.remarks,
    )

    try:
        roster_repository.create(
            db=db,
            roster=roster,
        )

        db.commit()
        db.refresh(roster)

        return to_roster_response(roster)

    except Exception:
        db.rollback()
        raise


def get_rosters(
    db: Session,
    page: int,
    page_size: int,
    search: str | None,
    shift_id: str | None,
    status: str | None,
    sort_by: str = "roster_date",
    sort_order: str = "asc",
) -> RosterListResponse:
    """
    Retrieve rosters with search, filtering,
    sorting and pagination.
    """

    rosters, total_records = (
        roster_repository.list_rosters(
            db=db,
            page=page,
            page_size=page_size,
            search=search,
            shift_id=shift_id,
            status=status,
            sort_by=sort_by,
            sort_order=sort_order,
        )
    )

    total_pages = ceil(total_records / page_size) if total_records else 1

    return RosterListResponse(
        page=page,
        page_size=page_size,
        total_records=total_records,
        total_pages=total_pages,
        rosters=[
            to_roster_response(roster)
            for roster in rosters
        ],
    )


def get_roster_by_id(
    db: Session,
    roster_id: str,
) -> RosterResponse:
    """
    Retrieve a roster by ID.
    """

    roster = _get_roster_or_raise(
        db,
        roster_id,
    )

    return to_roster_response(roster)


def update_roster(
    db: Session,
    roster_id: str,
    request: UpdateRosterRequest,
) -> RosterResponse:
    """
    Update an existing roster.
    """

    roster = _get_roster_or_raise(
        db,
        roster_id,
    )

    update_data = request.model_dump(
        exclude_unset=True,
    )

    for field, value in update_data.items():
        setattr(
            roster,
            field,
            value,
        )

    try:
        roster_repository.update(
            db,
            roster,
        )

        db.commit()
        db.refresh(roster)

        return to_roster_response(roster)

    except Exception:
        db.rollback()
        raise


def delete_roster(
    db: Session,
    roster_id: str,
) -> None:
    """
    Delete a roster.
    """

    roster = _get_roster_or_raise(
        db,
        roster_id,
    )

    try:
        roster_repository.delete(
            db,
            roster,
        )

        db.commit()

    except Exception:
        db.rollback()
        raise


def _get_roster_or_raise(
    db: Session,
    roster_id: str,
) -> Roster:
    """
    Retrieve a roster or raise 404.
    """

    roster = roster_repository.get_by_id(
        db,
        roster_id,
    )

    if roster is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Roster '{roster_id}' not found.",
        )

    return roster