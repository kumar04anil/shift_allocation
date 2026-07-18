from datetime import date

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.common.constants import ROSTER_SORT_FIELDS
from app.common.filtering import apply_filters
from app.common.pagination import apply_pagination
from app.common.searching import apply_search
from app.common.sorting_db import apply_sorting
from app.models.roster import Roster
from app.models.roster_assignment import RosterAssignment


# ==========================================================
# Roster
# ==========================================================

def create(
    db: Session,
    roster: Roster,
) -> Roster:
    """
    Persist a new roster.
    """
    db.add(roster)
    return roster


def get_by_id(
    db: Session,
    roster_id: str,
) -> Roster | None:
    """
    Retrieve a roster using the business ID.
    """
    stmt = select(Roster).where(
        Roster.roster_id == roster_id
    )

    return db.scalar(stmt)


def get_by_shift_and_date(
    db: Session,
    shift_id: str,
    roster_date: date,
) -> Roster | None:
    """
    Retrieve a roster for a shift on a given date.
    """
    stmt = (
        select(Roster)
        .where(
            Roster.shift_id == shift_id,
            Roster.roster_date == roster_date,
        )
    )

    return db.scalar(stmt)


def list_rosters(
    db: Session,
    page: int,
    page_size: int,
    search: str | None = None,
    shift_id: str | None = None,
    status: str | None = None,
    sort_by: str = "roster_date",
    sort_order: str = "asc",
) -> tuple[list[Roster], int]:
    """
    Retrieve rosters with search, filter,
    sorting and pagination.
    """

    stmt = select(Roster)

    # Search
    stmt = apply_search(
        stmt=stmt,
        model=Roster,
        search=search,
        searchable_fields=(
            "roster_id",
            "remarks",
        ),
    )

    # Filters
    stmt = apply_filters(
        stmt=stmt,
        model=Roster,
        shift_id=shift_id,
        status=status,
    )

    # Total records
    count_stmt = select(func.count()).select_from(
        stmt.subquery()
    )

    total_records = db.scalar(count_stmt) or 0

    # Sorting
    stmt = apply_sorting(
        stmt=stmt,
        model=Roster,
        sort_by=sort_by,
        sort_order=sort_order,
        allowed_fields=ROSTER_SORT_FIELDS,
    )

    # Pagination
    stmt = apply_pagination(
        stmt=stmt,
        page=page,
        page_size=page_size,
    )

    rosters = db.scalars(stmt).all()

    return rosters, total_records


def update(
    db: Session,
    roster: Roster,
) -> Roster:
    """
    Persist updates to an existing roster.
    """
    db.add(roster)
    return roster


def delete(
    db: Session,
    roster: Roster,
) -> None:
    """
    Delete a roster.
    """
    db.delete(roster)


# ==========================================================
# Assignment
# ==========================================================

def create_assignment(
    db: Session,
    assignment: RosterAssignment,
) -> RosterAssignment:
    """
    Persist a new roster assignment.
    """
    db.add(assignment)
    return assignment


def get_assignment(
    db: Session,
    roster_id: str,
    employee_id: str,
) -> RosterAssignment | None:
    """
    Retrieve an employee assignment for a roster.
    """
    stmt = (
        select(RosterAssignment)
        .where(
            RosterAssignment.roster_id == roster_id,
            RosterAssignment.employee_id == employee_id,
        )
    )

    return db.scalar(stmt)


def count_assignments(
    db: Session,
    roster_id: str,
) -> int:
    """
    Count assignments for a roster.
    """
    stmt = (
        select(func.count())
        .select_from(RosterAssignment)
        .where(
            RosterAssignment.roster_id == roster_id
        )
    )

    return db.scalar(stmt) or 0


def get_by_roster_and_employee(
    db: Session,
    roster_id: str,
    employee_id: str,
) -> RosterAssignment | None:
    """
    Retrieve all assignments for a roster.
    """
    stmt = (
        select(RosterAssignment)
        .where(
            RosterAssignment.roster_id == roster_id
        )
    )

    return db.scalars(stmt).all()


def update_assignment(
    db: Session,
    assignment: RosterAssignment,
) -> RosterAssignment:
    """
    Persist updates to an assignment.
    """
    db.add(assignment)
    return assignment


def delete_assignment(
    db: Session,
    assignment: RosterAssignment,
) -> None:
    """
    Delete an assignment.
    """
    db.delete(assignment)

def get_assignment_by_id(
    db: Session,
    assignment_id: str,
) -> RosterAssignment | None:
    """
    Retrieve an assignment by business ID.
    """

    stmt = select(RosterAssignment).where(
        RosterAssignment.assignment_id == assignment_id
    )

    return db.scalar(stmt)

def get_assignments(
    db: Session,
    roster_id: str,
) -> list[RosterAssignment]:
    """
    Retrieve all assignments for a roster.
    """

    stmt = select(RosterAssignment).where(
        RosterAssignment.roster_id == roster_id
    )

    return db.scalars(stmt).all()