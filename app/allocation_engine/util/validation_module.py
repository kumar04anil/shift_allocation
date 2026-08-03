"""
Validation modules used across Allocation Engine.
"""

from enum import StrEnum


class ValidationModule(StrEnum):
    """
    Modules participating in Allocation Engine validation.
    """

    EMPLOYEE = "Employee"

    SHIFT = "Shift"

    LEAVE = "Leave"

    ROSTER = "Roster"

    CONFIGURATION = "Configuration"

    ALLOCATION = "Allocation"

    SYSTEM = "System"