from fastapi import HTTPException, status
from sqlalchemy import asc, desc
from sqlalchemy.sql import Select


def apply_sorting(
    stmt: Select,
    model,
    sort_by: str,
    sort_order: str,
    allowed_fields: tuple[str, ...],
) -> Select:
    """
    Apply sorting to a SQLAlchemy Select statement.
    """

    if sort_by not in allowed_fields:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid sort field '{sort_by}'."
        )

    sort_order = sort_order.lower()

    if sort_order not in ("asc", "desc"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="sort_order must be 'asc' or 'desc'."
        )

    column = getattr(model, sort_by)

    if sort_order == "desc":
        return stmt.order_by(desc(column))

    return stmt.order_by(asc(column))