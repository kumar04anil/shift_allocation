from sqlalchemy import asc, desc, or_

def apply_search(
    stmt,
    model,
    search: str | None,
    searchable_fields: tuple[str, ...],
):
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

    return stmt.where(or_(*conditions))