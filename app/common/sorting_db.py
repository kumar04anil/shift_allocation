from sqlalchemy import asc, desc


def apply_sorting(
    stmt,
    model,
    allowed_fields: tuple[str, ...],
    sort_by: str,
    sort_order: str,
):
    """
    Apply ORDER BY.
    """

    if sort_by not in allowed_fields:
        sort_by = allowed_fields[0]

    column = getattr(model, sort_by)

    if sort_order.lower() == "desc":
        return stmt.order_by(desc(column))

    return stmt.order_by(asc(column))