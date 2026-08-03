"""
Final Allocation Engine response.
"""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.allocation_engine.result.conflict_report import ConflictReport
from app.allocation_engine.result.validation_result import ValidationResult
from app.models.roster_assignment import RosterAssignment


class AllocationResult(BaseModel):
    """
    Final response returned by the Allocation Engine.
    """

    model_config = ConfigDict(
        validate_assignment=True,
        arbitrary_types_allowed=True,
    )

    success: bool = True

    validation_result: ValidationResult = Field(
        default_factory=ValidationResult,
    )

    assignments: list[RosterAssignment] = Field(
        default_factory=list,
    )

    total_assignments: int = 0

    total_managers_allocated: int = 0

    total_shift_incharges_allocated: int = 0

    execution_time_ms: int = 0

    conflict_report: ConflictReport | None = None

    generated_at: datetime = Field(
        default_factory=datetime.utcnow,
    )

    def add_assignment(
        self,
        assignment: RosterAssignment,
    ) -> None:
        """
        Add a generated roster assignment.
        """
        self.assignments.append(assignment)
        self.total_assignments += 1