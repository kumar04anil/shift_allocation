"""
Allocation request DTO.
"""

from pydantic import BaseModel


class AllocationRequest(BaseModel):
    """
    Allocation request.
    """

    roster_id: int