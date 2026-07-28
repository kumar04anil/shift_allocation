"""
Runtime roster context used by Allocation Engine.
"""

from datetime import date
from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from app.models.roster import Roster


class RosterContext(BaseModel):
    """
    Runtime information about the roster during allocation.
    """

    model_config = ConfigDict(
        arbitrary_types_allowed=True,
    )

    roster: Roster

    allocation_date: date

    status: str

    metadata: dict[str, Any] = Field(default_factory=dict)