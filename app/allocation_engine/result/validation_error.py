"""
Represents a blocking validation error.
"""

from pydantic import BaseModel


class ValidationError(BaseModel):
    """
    Represents one validation error.
    """

    code: str

    module: str

    entity_id: str | None = None

    field: str | None = None

    message: str

    suggestion: str | None = None

    severity: str = "ERROR"