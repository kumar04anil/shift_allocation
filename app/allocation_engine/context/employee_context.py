"""
Runtime employee context used by Allocation Engine.
"""

from datetime import date
from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from app.models.employee import Employee


class EmployeeContext(BaseModel):
    """
    Runtime information about one employee during allocation.
    """

    model_config = ConfigDict(
        arbitrary_types_allowed=True,
    )

    employee: Employee

    #
    # Eligibility
    #

    is_manager: bool = False

    is_shift_incharge: bool = False

    is_on_leave: bool = False

    is_week_off: bool = False

    #
    # Allocation State
    #

    is_allocated: bool = False

    allocated_shift_id: int | None = None

    allocated_date: date | None = None

    employee_rank: str | None = None

    metadata: dict[str, Any] = Field(
        default_factory=dict,
    )