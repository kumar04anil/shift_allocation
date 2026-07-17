from sqlalchemy.sql import Select


def apply_filters(
    stmt: Select,
    model,
    **filters,
) -> Select:
    """
    Apply equality-based filters to a SQLAlchemy Select statement.

    Example:
        stmt = apply_filters(
            stmt,
            Employee,
            department="IT",
            active=True,
            is_manager=False,
        )
    """

    for field, value in filters.items():

        if value is None:
            continue

        stmt = stmt.where(
            getattr(model, field) == value
        )

    return stmt