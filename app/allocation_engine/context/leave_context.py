"""
Runtime leave context used by Allocation Engine.
"""

from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from app.models.leave import Leave


class LeaveContext(BaseModel):
    """
    Runtime information about one leave.
    """

    model_config = ConfigDict(
        arbitrary_types_allowed=True,
    )

    leave: Leave

    metadata: dict[str, Any] = Field(
        default_factory=dict,
    )