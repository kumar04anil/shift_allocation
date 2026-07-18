from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.common.pagination import apply_pagination
from app.common.searching import apply_search
from app.common.sorting_db import apply_sorting
from app.models.roster import Roster
from app.models.roster_assignment import RosterAssignment
from sqlalchemy import select

ASSIGNMENT_SORT_FIELDS = (
    "assignment_id",
    "assignment_date",
    "employee_id",
    "shift_id",
)


# ==========================================================
# CREATE
# ==========================================================

def create(
    db: Session,
    assignment: RosterAssignment,
) -> RosterAssignment:

    db.add(assignment)

    return assignment


# ==========================================================
# FIND
# ==========================================================

def get_by_assignment_id(
    db: Session,
    assignment_id: str,
) -> RosterAssignment | None:

    stmt = (
        select(RosterAssignment)
        .where(
            RosterAssignment.assignment_id == assignment_id
        )
    )

    return db.scalar(stmt)


def exists(
    db: Session,
    assignment_id: str,
) -> bool:

    stmt = (
        select(RosterAssignment.assignment_id)
        .where(
            RosterAssignment.assignment_id == assignment_id
        )
    )

    return db.scalar(stmt) is not None


# ==========================================================
# LIST
# ==========================================================

def list_assignments(
    db: Session,
    page: int,
    page_size: int,
    search: str | None,
    sort_by: str = "assignment_date",
    sort_order: str = "asc",
) -> tuple[list[RosterAssignment], int]:

    stmt = select(RosterAssignment)

    stmt = apply_search(
        stmt=stmt,
        model=RosterAssignment,
        search=search,
        searchable_fields=(
            "assignment_id",
            "employee_id",
            "shift_id",
        ),
    )

    count_stmt = (
        select(func.count())
        .select_from(stmt.subquery())
    )

    total_records = db.scalar(count_stmt) or 0

    stmt = apply_sorting(
        stmt=stmt,
        model=RosterAssignment,
        sort_by=sort_by,
        sort_order=sort_order,
        allowed_fields=ASSIGNMENT_SORT_FIELDS,
    )

    stmt = apply_pagination(
        stmt=stmt,
        page=page,
        page_size=page_size,
    )

    assignments = db.scalars(stmt).all()

    return assignments, total_records


# ==========================================================
# UPDATE
# ==========================================================

def update(
    db: Session,
    assignment: RosterAssignment,
) -> RosterAssignment:

    db.add(assignment)

    return assignment


# ==========================================================
# DELETE
# ==========================================================

def delete(
    db: Session,
    assignment: RosterAssignment,
) -> None:

    db.delete(assignment)


def get_by_roster_and_employee(
    db: Session,
    roster_id: str,
    employee_id: str,
) -> RosterAssignment | None:

    stmt = (
        select(RosterAssignment)
        .where(
            RosterAssignment.roster_id == roster_id,
            RosterAssignment.employee_id == employee_id,
        )
    )

    return db.scalar(stmt)