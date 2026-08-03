"""
SQLAlchemy implementation of AllocationRepository.
"""

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.allocation_engine.repository.allocation_repository import (
    AllocationRepository,
)
from app.models.employee import Employee
from app.models.leave import Leave
from app.models.roster import Roster
from app.models.roster_assignment import RosterAssignment
from app.models.shift import Shift


class SqlAllocationRepository(AllocationRepository):
    """
    SQLAlchemy implementation for Allocation Engine.
    """

    def __init__(
        self,
        db: Session,
    ) -> None:
        self._db = db

    def get_roster(
        self,
        roster_id: int,
    ) -> Roster | None:

        stmt = (
            select(Roster)
            .where(Roster.id == roster_id)
        )

        return self._db.scalar(stmt)

    def get_shift(
        self,
        shift_id: str,
    ) -> Shift | None:

        stmt = (
            select(Shift)
            .where(Shift.shift_id == shift_id)
        )

        return self._db.scalar(stmt)

    def get_active_employees(
        self,
    ) -> list[Employee]:

        stmt = (
            select(Employee)
            .where(Employee.active.is_(True))
        )

        return list(self._db.scalars(stmt).all())

    def get_leave_records(
        self,
        roster_date,
    ) -> list[Leave]:

        stmt = (
            select(Leave)
            .where(Leave.leave_date == roster_date)
        )

        return list(self._db.scalars(stmt).all())

    def get_existing_assignments(
        self,
        roster_id: str,
    ) -> list[RosterAssignment]:

        stmt = (
            select(RosterAssignment)
            .where(RosterAssignment.roster_id == roster_id)
        )

        return list(self._db.scalars(stmt).all())