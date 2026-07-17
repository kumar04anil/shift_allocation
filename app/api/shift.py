from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.shift import (
    CreateShiftRequest,
    UpdateShiftRequest,
    ShiftListResponse,
    ShiftResponse,
)
from app.services import shift_service

router = APIRouter(
    prefix="/api/v1/shifts",
    tags=["Shift Management"],
)


@router.post(
    "",
    response_model=ShiftResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_shift(
    request: CreateShiftRequest,
    db: Session = Depends(get_db),
):
    return shift_service.create_shift(
        db,
        request,
    )


@router.get(
    "",
    response_model=ShiftListResponse,
    status_code=status.HTTP_200_OK,
)
def get_shifts(
    db: Session = Depends(get_db),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=10, ge=1, le=100),
    search: str | None = Query(default=None),
    active: bool | None = Query(default=None),
    allow_overtime: bool | None = Query(default=None),
    sort_by: str = Query(default="shift_name"),
    sort_order: str = Query(default="asc"),
):
    return shift_service.get_shifts(
        db=db,
        page=page,
        page_size=page_size,
        search=search,
        active=active,
        allow_overtime=allow_overtime,
        sort_by=sort_by,
        sort_order=sort_order,
    )


@router.patch(
    "/{shift_id}",
    response_model=ShiftResponse,
    status_code=status.HTTP_200_OK,
)
def update_shift(
    shift_id: str,
    request: UpdateShiftRequest,
    db: Session = Depends(get_db),
):
    return shift_service.update_shift(
        db,
        shift_id,
        request,
    )


@router.delete(
    "/{shift_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_shift(
    shift_id: str,
    db: Session = Depends(get_db),
):
    shift_service.delete_shift(
        db,
        shift_id,
    )