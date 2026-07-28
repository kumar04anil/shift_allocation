"""
Runtime shift context used by Allocation Engine.
"""

from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from app.models.shift import Shift


class ShiftContext(BaseModel):
    """
    Runtime information about one shift during allocation.
    """

    model_config = ConfigDict(
        arbitrary_types_allowed=True,
    )

    shift: Shift

    required_employees: int = 0

    current_employee_count: int = 0

    required_managers: int = 1

    current_manager_count: int = 0

    required_shift_incharges: int = 1

    current_shift_incharge_count: int = 0

    metadata: dict[str, Any] = Field(default_factory=dict)