"""
Represents one allocation conflict.
"""

from pydantic import BaseModel


class Conflict(BaseModel):
    """
    Represents one allocation conflict.
    """

    code: str

    module: str

    entity_id: str | None = None

    message: str

    suggestion: str | None = None

    auto_resolvable: bool = False

    resolved: bool = False