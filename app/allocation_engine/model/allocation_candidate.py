"""
Represents an eligible employee for allocation.
"""

from pydantic import BaseModel

from app.allocation_engine.context.employee_context import EmployeeContext


class AllocationCandidate(BaseModel):
    """
    Candidate selected for allocation.
    """

    employee_context: EmployeeContext

    priority: int = 0

    allocated: bool = False