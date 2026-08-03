"""
Allocation execution statistics.
"""

from pydantic import BaseModel


class AllocationStatistics(BaseModel):
    """
    Statistics generated during allocation.
    """

    total_employees: int = 0

    total_allocated: int = 0

    total_managers_allocated: int = 0

    total_shift_incharges_allocated: int = 0

    total_week_offs: int = 0

    total_leaves: int = 0

    total_conflicts: int = 0

    execution_time_ms: int = 0