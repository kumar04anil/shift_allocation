"""
Allocation service.
"""

from sqlalchemy.orm import Session

from app.allocation_engine.dto.allocation_request import AllocationRequest
from app.allocation_engine.dto.allocation_response import AllocationResponse
from app.allocation_engine.factory.allocation_factory import AllocationFactory


class AllocationService:
    """
    Service responsible for roster allocation.
    """

    def __init__(
        self,
        db: Session,
    ) -> None:
        self._allocation_engine = AllocationFactory.create(
            db=db,
        )

    def allocate(
        self,
        roster_id: int,
    ) -> AllocationResponse:
        """
        Execute roster allocation.
        """

        request = AllocationRequest(
            roster_id=roster_id,
        )

        return self._allocation_engine.allocate(
            request,
        )