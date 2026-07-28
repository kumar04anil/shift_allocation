"""
Final Allocation Engine response.
"""

from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.allocation_engine.result.conflict_report import ConflictReport
from app.allocation_engine.result.validation_result import ValidationResult


class AllocationResult(BaseModel):
    """
    Represents the final result returned by the Allocation Engine.
    """

    model_config = ConfigDict(
        frozen=True,
    )

    success: bool

    execution_time_ms: int

    total_assignments: int

    validation_result: ValidationResult

    conflict_report: ConflictReport

    generated_at: datetime