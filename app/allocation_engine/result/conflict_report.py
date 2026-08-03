"""
Conflict report generated during allocation.
"""

from pydantic import BaseModel, ConfigDict, Field

from app.allocation_engine.result.conflict import Conflict


class ConflictReport(BaseModel):
    """
    Represents all conflicts detected during allocation.
    """

    model_config = ConfigDict(
        validate_assignment=True,
    )

    has_conflicts: bool = False

    conflicts: list[Conflict] = Field(
        default_factory=list,
    )

    resolved_conflicts: list[Conflict] = Field(
        default_factory=list,
    )

    unresolved_conflicts: list[Conflict] = Field(
        default_factory=list,
    )

    def add_conflict(
        self,
        conflict: Conflict,
    ) -> None:
        self.has_conflicts = True
        self.conflicts.append(conflict)

        if conflict.resolved:
            self.resolved_conflicts.append(conflict)
        else:
            self.unresolved_conflicts.append(conflict)