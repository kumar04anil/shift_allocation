"""
Repository contract for Allocation Engine.
"""

from abc import ABC, abstractmethod

from app.models.employee import Employee
from app.models.leave import Leave
from app.models.roster import Roster
from app.models.roster_assignment import RosterAssignment
from app.models.shift import Shift


class AllocationRepository(ABC):
    """
    Repository contract used by Allocation Engine.
    """

    @abstractmethod
    def get_roster(
        self,
        roster_id: int,
    ) -> Roster | None:
        """
        Load roster.
        """
        pass

    @abstractmethod
    def get_shift(
        self,
        shift_id: str,
    ) -> Shift | None:
        """
        Load shift by shift id.
        """
        pass

    @abstractmethod
    def get_active_employees(
        self,
    ) -> list[Employee]:
        """
        Load all active employees.
        """
        pass

    @abstractmethod
    def get_leave_records(
        self,
        roster_date,
    ) -> list[Leave]:
        """
        Load leave records for roster date.
        """
        pass

    @abstractmethod
    def get_existing_assignments(
        self,
        roster_id: str,
    ) -> list[RosterAssignment]:
        """
        Load existing assignments.
        """
        pass