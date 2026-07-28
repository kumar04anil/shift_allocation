"""
Validation result model for the Allocation Engine.
"""

from pydantic import BaseModel, ConfigDict


class ValidationResult(BaseModel):
    """
    Represents the outcome of allocation validation.
    """

    model_config = ConfigDict(
        frozen=True,
    )

    success: bool

    failed_rules: list[str] = []

    messages: list[str] = []