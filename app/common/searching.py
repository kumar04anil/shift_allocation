from sqlalchemy import or_
from sqlalchemy.sql import Select


def apply_search(
    stmt: Select,
    model,
    search: str | None,
    searchable_fields: tuple[str, ...],
) -> Select:
    """
    Apply case-insensitive search across multiple fields.
    """

    if not search:
        return stmt

    search = f"%{search.strip()}%"

    conditions = [
        getattr(model, field).ilike(search)
        for field in searchable_fields
    ]

    return stmt.where(
        or_(*conditions)
    )