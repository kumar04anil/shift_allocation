from fastapi import HTTPException, status
from httpx import request
from sqlalchemy.orm import Session

from app.common.constants import SHIFT_SORT_FIELDS
from app.mappers.shift_mapper import to_shift_response
from app.models.shift import Shift
from app.repositories import shift_repository
from app.schemas.shift import (
    CreateShiftRequest,
    UpdateShiftRequest,
    ShiftListResponse,
    ShiftResponse,
)
from app.services import business_id_service
from app.utils.id_generator import (
    generate_shift_id,
)
from app.utils.time_utils import shift_duration_minutes


def create_shift(
    db: Session,
    request: CreateShiftRequest,
) -> ShiftResponse:
    """
    Create a new shift after validating business rules.
    """

    _validate_shift_request(
        db,
        request,
    )

    shift_sequence = business_id_service.get_next_sequence(
        db=db,
        sequence_name="SHIFT",
        prefix="SFT",
    )

    shift_id = generate_shift_id(
        prefix="SFT",
        sequence=shift_sequence,
    )

    shift = Shift(
        shift_id=shift_id,
        shift_code=request.shift_code,
        shift_name=request.shift_name,
        start_time=request.start_time,
        end_time=request.end_time,
        handover_duration_minutes=request.handover_duration_minutes,
        minimum_staff=request.minimum_staff,
        maximum_staff=request.maximum_staff,
        allow_overtime=request.allow_overtime,
        active=True,
    )

    try:
        shift_repository.create(
            db,
            shift,
        )

        db.commit()

        db.refresh(shift)

        return to_shift_response(shift)

    except Exception:
        db.rollback()
        raise


def _validate_shift_request(
    db: Session,
    request: CreateShiftRequest,
) -> None:
    """
    Validate a shift before creation.
    """

    if shift_repository.get_by_shift_code(
        db,
        request.shift_code,
    ):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Shift code '{request.shift_code}' already exists.",
        )

    if shift_repository.get_by_shift_name(
        db,
        request.shift_name,
    ):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Shift name '{request.shift_name}' already exists.",
        )

    if request.minimum_staff > request.maximum_staff:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Minimum staff cannot be greater than maximum staff.",
        )

    duration = shift_duration_minutes(
        request.start_time,
        request.end_time,
    )

    if duration > (16 * 60):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Shift duration cannot exceed 16 hours.",
        )

    if request.handover_duration_minutes >= duration:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Handover duration must be less than shift duration.",
        )


def get_shifts(
    db: Session,
    page: int,
    page_size: int,
    search: str | None,
    active: bool | None,
    allow_overtime: bool | None,
    sort_by: str = "shift_name",
    sort_order: str = "asc",
) -> ShiftListResponse:
    """
    Retrieve paginated shifts.
    """

    shifts, total_records = shift_repository.list_shifts(
        db=db,
        page=page,
        page_size=page_size,
        search=search,
        active=active,
        allow_overtime=allow_overtime,
        sort_by=sort_by,
        sort_order=sort_order,
    )

    total_pages = (
        total_records + page_size - 1
    ) // page_size

    return ShiftListResponse(
        page=page,
        page_size=page_size,
        total_records=total_records,
        total_pages=total_pages,
        shifts=[
            to_shift_response(shift)
            for shift in shifts
        ],
    )


def _get_shift_or_raise(
    db: Session,
    shift_id: str,
) -> Shift:
    """
    Retrieve a shift by business ID or raise 404.
    """

    shift = shift_repository.get_by_shift_id(
        db,
        shift_id,
    )

    if shift is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Shift '{shift_id}' not found.",
        )

    return shift


def get_shift_by_id(
    db: Session,
    shift_id: str,
) -> ShiftResponse:
    """
    Retrieve a shift by business ID.
    """

    shift = _get_shift_or_raise(
        db,
        shift_id,
    )

    return to_shift_response(
        shift,
    )

def update_shift(
    db: Session,
    shift_id: str,
    request: UpdateShiftRequest,
) -> ShiftResponse:
    """
    Update an existing shift.
    """

    shift = _get_shift_or_raise(
        db,
        shift_id,
    )

    # Validate duplicate shift code
    if (
        request.shift_code is not None
        and request.shift_code != shift.shift_code
        and shift_repository.get_by_shift_code(
            db,
            request.shift_code,
        )
    ):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Shift code '{request.shift_code}' already exists.",
        )

    # Validate duplicate shift name
    if (
        request.shift_name is not None
        and request.shift_name != shift.shift_name
        and shift_repository.get_by_shift_name(
            db,
            request.shift_name,
        )
    ):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Shift name '{request.shift_name}' already exists.",
        )

    update_data = request.model_dump(
        exclude_unset=True,
    )

    for field, value in update_data.items():
        setattr(
            shift,
            field,
            value,
        )

    # Business validations
    if shift.minimum_staff > shift.maximum_staff:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Minimum staff cannot be greater than maximum staff.",
        )

    duration = shift_duration_minutes(
        shift.start_time,
        shift.end_time,
    )

    if duration > (16 * 60):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Shift duration cannot exceed 16 hours.",
        )

    if shift.handover_duration_minutes >= duration:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Handover duration must be less than shift duration.",
        )

    try:
        shift_repository.update(
            db,
            shift,
        )

        db.commit()

        db.refresh(
            shift,
        )

        return to_shift_response(
            shift,
        )

    except Exception:
        db.rollback()
        raise


def delete_shift(
    db: Session,
    shift_id: str,
) -> None:
    """
    Delete an existing shift.
    """

    shift = _get_shift_or_raise(
        db,
        shift_id,
    )

    try:
        shift_repository.delete(
            db,
            shift,
        )

        db.commit()

    except Exception:
        db.rollback()
        raise