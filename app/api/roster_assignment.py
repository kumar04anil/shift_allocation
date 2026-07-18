from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.roster_assignment import (
    CreateRosterAssignmentRequest,
    UpdateRosterAssignmentRequest,
    RosterAssignmentListResponse,
    RosterAssignmentResponse,
)
from app.services import roster_assignment_service

router = APIRouter(
    prefix="/roster-assignments",
    tags=["Roster Assignment"],
)


@router.post(
    "",
    response_model=RosterAssignmentResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_assignment(
    request: CreateRosterAssignmentRequest,
    db: Session = Depends(get_db),
):
    return roster_assignment_service.create_assignment(
        db=db,
        request=request,
    )


@router.get(
    "",
    response_model=RosterAssignmentListResponse,
)
def list_assignments(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    search: str | None = None,
    sort_by: str = "assignment_date",
    sort_order: str = "asc",
    db: Session = Depends(get_db),
):
    return roster_assignment_service.get_assignments(
        db=db,
        page=page,
        page_size=page_size,
        search=search,
        sort_by=sort_by,
        sort_order=sort_order,
    )


@router.get(
    "/{assignment_id}",
    response_model=RosterAssignmentResponse,
)
def get_assignment(
    assignment_id: str,
    db: Session = Depends(get_db),
):
    return roster_assignment_service.get_assignment_by_id(
        db=db,
        assignment_id=assignment_id,
    )


@router.patch(
    "/{assignment_id}",
    response_model=RosterAssignmentResponse,
)
def update_assignment(
    assignment_id: str,
    request: UpdateRosterAssignmentRequest,
    db: Session = Depends(get_db),
):
    return roster_assignment_service.update_assignment(
        db=db,
        assignment_id=assignment_id,
        request=request,
    )


@router.delete(
    "/{assignment_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_assignment(
    assignment_id: str,
    db: Session = Depends(get_db),
):
    roster_assignment_service.delete_assignment(
        db=db,
        assignment_id=assignment_id,
    )