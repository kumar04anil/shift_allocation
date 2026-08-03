"""
Allocation API.
"""

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.services.allocation_service import AllocationService

router = APIRouter(
    prefix="/allocation",
    tags=["Allocation"],
)


@router.post(
    "/{roster_id}",
    status_code=status.HTTP_200_OK,
)
def allocate_roster(
    roster_id: int,
    db: Session = Depends(get_db),
):
    """
    Execute roster allocation.
    """

    service = AllocationService(
        db=db,
    )

    return service.allocate(
        roster_id=roster_id,
    )