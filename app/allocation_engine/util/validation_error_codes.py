"""
Validation error codes used across Allocation Engine.
"""

from enum import Enum


class ValidationErrorCode(str, Enum):
    """
    Standard validation error codes.
    """

    # ============================================================
    # Employee Validation
    # ============================================================

    EMPLOYEE_NOT_FOUND = "EMPLOYEE_NOT_FOUND"

    EMPLOYEE_INACTIVE = "EMPLOYEE_INACTIVE"

    EMPLOYEE_ID_MISSING = "EMPLOYEE_ID_MISSING"

    EMPLOYEE_NAME_MISSING = "EMPLOYEE_NAME_MISSING"

    DEPARTMENT_MISSING = "DEPARTMENT_MISSING"

    DESIGNATION_MISSING = "DESIGNATION_MISSING"


    # ============================================================
    # Shift Validation
    # ============================================================

    SHIFT_NOT_FOUND = "SHIFT_NOT_FOUND"

    SHIFT_INACTIVE = "SHIFT_INACTIVE"

    SHIFT_CAPACITY_INVALID = "SHIFT_CAPACITY_INVALID"

    SHIFT_MANAGER_REQUIRED = "SHIFT_MANAGER_REQUIRED"


    # ============================================================
    # Leave Validation
    # ============================================================

    LEAVE_RECORD_INVALID = "LEAVE_RECORD_INVALID"

    LEAVE_DATE_INVALID = "LEAVE_DATE_INVALID"


    # ============================================================
    # Roster Validation
    # ============================================================

    ROSTER_NOT_FOUND = "ROSTER_NOT_FOUND"

    ROSTER_ALREADY_PUBLISHED = "ROSTER_ALREADY_PUBLISHED"

    ROSTER_LOCKED = "ROSTER_LOCKED"


    # ============================================================
    # Configuration Validation
    # ============================================================

    CONFIGURATION_NOT_FOUND = "CONFIGURATION_NOT_FOUND"

    CONFIGURATION_INVALID = "CONFIGURATION_INVALID"


    # ============================================================
    # Allocation Validation
    # ============================================================

    EMPLOYEE_ALREADY_ALLOCATED = (
        "EMPLOYEE_ALREADY_ALLOCATED"
    )

    SHIFT_OVER_CAPACITY = (
        "SHIFT_OVER_CAPACITY"
    )

    MANAGER_NOT_AVAILABLE = (
        "MANAGER_NOT_AVAILABLE"
    )

    SHIFT_INCHARGE_NOT_AVAILABLE = (
        "SHIFT_INCHARGE_NOT_AVAILABLE"
    )

    MINIMUM_EMPLOYEE_REQUIREMENT_NOT_MET = (
        "MINIMUM_EMPLOYEE_REQUIREMENT_NOT_MET"
    )


    # ============================================================
    # System Validation
    # ============================================================

    UNKNOWN_VALIDATION_ERROR = (
        "UNKNOWN_VALIDATION_ERROR"
    )

    ROSTER_NOT_FOUND = "ROSTER_NOT_FOUND"

    ROSTER_DATE_MISSING = "ROSTER_DATE_MISSING"

    ROSTER_STATUS_MISSING = "ROSTER_STATUS_MISSING"

    ROSTER_ALREADY_PUBLISHED = "ROSTER_ALREADY_PUBLISHED"

    ROSTER_LOCKED = "ROSTER_LOCKED"
    
    LEAVE_NOT_FOUND = "LEAVE_NOT_FOUND"

    LEAVE_EMPLOYEE_MISSING = "LEAVE_EMPLOYEE_MISSING"

    LEAVE_DATE_MISSING = "LEAVE_DATE_MISSING"

    LEAVE_STATUS_MISSING = "LEAVE_STATUS_MISSING"