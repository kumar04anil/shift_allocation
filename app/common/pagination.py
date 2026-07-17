from sqlalchemy.sql import Select


def apply_pagination(
    stmt: Select,
    page: int,
    page_size: int,
) -> Select:
    """
    Apply pagination to a SQLAlchemy Select statement.
    """

    if page < 1:
        page = 1

    if page_size < 1:
        page_size = 10

    return stmt.offset(
        (page - 1) * page_size
    ).limit(page_size)