"""
Allocation response DTO.
"""

from pydantic import BaseModel

from app.allocation_engine.result.allocation_result import AllocationResult


class AllocationResponse(BaseModel):
    """
    Allocation response returned by Allocation Engine.
    """

    result: AllocationResult

    class Config:
        arbitrary_types_allowed = True