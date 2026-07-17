from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.common.constants import SHIFT_SORT_FIELDS
from app.common.filtering import apply_filters
from app.common.pagination import apply_pagination
from app.common.searching import apply_search
from app.common.sorting_db import apply_sorting
from app.models.shift import Shift


def create(
    db: Session,
    shift: Shift,
) -> Shift:
    """
    Persist a new shift.
    """
    db.add(shift)
    return shift


def get_by_id(
    db: Session,
    shift_id: str,
) -> Shift | None:
    stmt = select(Shift).where(
        Shift.shift_id == shift_id
    )

    return db.scalar(stmt)


def get_by_shift_code(
    db: Session,
    shift_code: str,
) -> Shift | None:
    stmt = select(Shift).where(
        Shift.shift_code == shift_code
    )

    return db.scalar(stmt)


def get_by_shift_name(
    db: Session,
    shift_name: str,
) -> Shift | None:
    stmt = select(Shift).where(
        Shift.shift_name == shift_name
    )

    return db.scalar(stmt)


def exists_by_shift_code(
    db: Session,
    shift_code: str,
) -> bool:
    return (
        get_by_shift_code(
            db,
            shift_code,
        )
        is not None
    )


def exists_by_shift_name(
    db: Session,
    shift_name: str,
) -> bool:
    return (
        get_by_shift_name(
            db,
            shift_name,
        )
        is not None
    )


def list_shifts(
    db: Session,
    page: int,
    page_size: int,
    search: str | None = None,
    active: bool | None = None,
    allow_overtime: bool | None = None,
    sort_by: str = "shift_name",
    sort_order: str = "asc",
) -> tuple[list[Shift], int]:

    stmt = select(Shift)

    stmt = apply_search(
        stmt=stmt,
        model=Shift,
        search=search,
        searchable_fields=(
            "shift_name",
            "shift_code",
        ),
    )

    stmt = apply_filters(
        stmt=stmt,
        model=Shift,
        active=active,
        allow_overtime=allow_overtime,
    )

    count_stmt = select(func.count()).select_from(
        stmt.subquery()
    )

    total_records = db.scalar(count_stmt) or 0

    stmt = apply_sorting(
        stmt=stmt,
        model=Shift,
        allowed_fields=SHIFT_SORT_FIELDS,
        sort_by=sort_by,
        sort_order=sort_order,
    )

    stmt = apply_pagination(
        stmt=stmt,
        page=page,
        page_size=page_size,
    )

    shifts = db.scalars(stmt).all()

    return shifts, total_records


def update(
    db: Session,
    shift: Shift,
) -> Shift:
    """
    Persist updates to an existing shift.
    """
    db.add(shift)
    return shift


def delete(
    db: Session,
    shift: Shift,
) -> None:
    """
    Delete a shift.
    """
    db.delete(shift)