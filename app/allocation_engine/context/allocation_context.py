"""
Central runtime context used by Allocation Engine.
"""

from time import perf_counter
from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from app.allocation_engine.context.employee_context import EmployeeContext
from app.allocation_engine.context.leave_context import LeaveContext
from app.allocation_engine.context.roster_context import RosterContext
from app.allocation_engine.context.shift_context import ShiftContext
from app.models.roster_assignment import RosterAssignment


class AllocationContext(BaseModel):
    """
    Shared runtime context for one allocation execution.
    """

    model_config = ConfigDict(
        arbitrary_types_allowed=True,
    )

    roster: RosterContext

    employees: list[EmployeeContext] = Field(
        default_factory=list,
    )

    shifts: list[ShiftContext] = Field(
        default_factory=list,
    )

    leaves: list[LeaveContext] = Field(
        default_factory=list,
    )

    existing_assignments: list[RosterAssignment] = Field(
        default_factory=list,
    )

    #
    # Runtime allocation state
    #

    allocated_employees: list[EmployeeContext] = Field(
        default_factory=list,
    )

    execution_started_at: float = Field(
        default_factory=perf_counter,
    )

    metadata: dict[str, Any] = Field(
        default_factory=dict,
    )