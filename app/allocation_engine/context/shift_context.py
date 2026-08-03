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

    minimum_staff: int = 0

    allocated_staff: int = 0

    required_managers: int = 1

    allocated_managers: int = 0

    required_shift_incharges: int = 1

    allocated_shift_incharges: int = 0

    metadata: dict[str, Any] = Field(default_factory=dict)