def generate_employee_code(
    sequence: int,
) -> str:

    return f"EMP-{sequence:06d}"


def generate_employee_id(
    prefix: str,
    sequence: int,
) -> str:

    return f"{prefix}-{sequence:06d}"


def generate_shift_id(
    prefix: str,
    sequence: int,
) -> str:
    """
    Example:
        SFT-000001
        SFT-000002
    """

    return f"{prefix}-{sequence:06d}"


def generate_roster_id(
    prefix: str,
    sequence: int,
) -> str:
    """
    Generates business roster ID.

    Example:
        RST-000001
    """
    return f"{prefix}-{sequence:06d}"


def generate_assignment_id(
    prefix: str,
    sequence: int,
) -> str:
    """
    Generates business roster assignment ID.

    Example:
        RAS-000001
    """
    return f"{prefix}-{sequence:06d}"


def generate_leave_id(
    prefix: str,
    sequence: int,
) -> str:
    """
    Generates business leave ID.

    Example:
        LEV-000001
    """
    return f"{prefix}-{sequence:06d}"