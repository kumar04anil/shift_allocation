from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.db.session import get_db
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
from app.services import roster_service

router = APIRouter(
    prefix="/api/v1/rosters",
    tags=["Roster"],
)


@router.post(
    "",
    response_model=RosterResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_roster(
    request: CreateRosterRequest,
    db: Session = Depends(get_db),
):
    return roster_service.create_roster(
        db=db,
        request=request,
    )


@router.get(
    "",
    response_model=RosterListResponse,
    status_code=status.HTTP_200_OK,
)
def get_rosters(
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=10, ge=1, le=100),
    search: str | None = Query(default=None),
    shift_id: str | None = Query(default=None),
    status: str | None = Query(default=None),
    sort_by: str = Query(default="roster_date"),
    sort_order: str = Query(default="asc"),
    db: Session = Depends(get_db),
):
    return roster_service.get_rosters(
        db=db,
        page=page,
        page_size=page_size,
        search=search,
        shift_id=shift_id,
        status=status,
        sort_by=sort_by,
        sort_order=sort_order,
    )


@router.get(
    "/{roster_id}",
    response_model=RosterResponse,
    status_code=status.HTTP_200_OK,
)
def get_roster(
    roster_id: str,
    db: Session = Depends(get_db),
):
    return roster_service.get_roster_by_id(
        db=db,
        roster_id=roster_id,
    )


@router.patch(
    "/{roster_id}",
    response_model=RosterResponse,
    status_code=status.HTTP_200_OK,
)
def update_roster(
    roster_id: str,
    request: UpdateRosterRequest,
    db: Session = Depends(get_db),
):
    return roster_service.update_roster(
        db=db,
        roster_id=roster_id,
        request=request,
    )


@router.delete(
    "/{roster_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_roster(
    roster_id: str,
    db: Session = Depends(get_db),
):
    roster_service.delete_roster(
        db=db,
        roster_id=roster_id,
    )

@router.post(
    "/{roster_id}/assignments",
    response_model=AssignmentResponse,
    status_code=status.HTTP_201_CREATED,
)
def assign_employee(
    roster_id: str,
    request: CreateAssignmentRequest,
    db: Session = Depends(get_db),
):
    return roster_service.assign_employee(
        db=db,
        roster_id=roster_id,
        request=request,
    )

@router.get(
    "/{roster_id}/assignments",
    response_model=AssignmentListResponse,
    status_code=status.HTTP_200_OK,
)
def get_assignments(
    roster_id: str,
    db: Session = Depends(get_db),
):
    return roster_service.get_assignments(
        db=db,
        roster_id=roster_id,
    )

@router.patch(
    "/assignments/{assignment_id}",
    response_model=AssignmentResponse,
    status_code=status.HTTP_200_OK,
)
def update_assignment(
    assignment_id: str,
    request: UpdateAssignmentRequest,
    db: Session = Depends(get_db),
):
    return roster_service.update_assignment(
        db=db,
        assignment_id=assignment_id,
        request=request,
    )

@router.delete(
    "/assignments/{assignment_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_assignment(
    assignment_id: str,
    db: Session = Depends(get_db),
):
    roster_service.delete_assignment(
        db=db,
        assignment_id=assignment_id,
    )