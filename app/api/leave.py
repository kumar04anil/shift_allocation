from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.leave import (
    CreateLeaveRequest,
    UpdateLeaveRequest,
    LeaveResponse,
    LeaveListResponse,
)
from app.services import leave_service

router = APIRouter(
    prefix="/leaves",
    tags=["Leave"],
)

@router.post(
    "",
    response_model=LeaveResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_leave(
    request: CreateLeaveRequest,
    db: Session = Depends(get_db),
):
    return leave_service.create_leave(
        db=db,
        request=request,
    )

@router.get(
    "",
    response_model=LeaveListResponse,
)
def list_leaves(
    db: Session = Depends(get_db),
):
    return leave_service.list_leaves(
        db=db,
    )

@router.get(
    "/{leave_id}",
    response_model=LeaveResponse,
)
def get_leave(
    leave_id: str,
    db: Session = Depends(get_db),
):
    return leave_service.get_leave(
        db=db,
        leave_id=leave_id,
    )

@router.patch(
    "/{leave_id}",
    response_model=LeaveResponse,
)
def update_leave(
    leave_id: str,
    request: UpdateLeaveRequest,
    db: Session = Depends(get_db),
):
    return leave_service.update_leave(
        db=db,
        leave_id=leave_id,
        request=request,
    )

@router.delete(
    "/{leave_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_leave(
    leave_id: str,
    db: Session = Depends(get_db),
):
    leave_service.delete_leave(
        db=db,
        leave_id=leave_id,
    )