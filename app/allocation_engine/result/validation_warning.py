"""
Represents a non-blocking validation warning.
"""

from pydantic import BaseModel


class ValidationWarning(BaseModel):
    """
    Represents one validation warning.
    """

    code: str

    module: str

    entity_id: str | None = None

    field: str | None = None

    message: str

    suggestion: str | None = None

    severity: str = "WARNING"