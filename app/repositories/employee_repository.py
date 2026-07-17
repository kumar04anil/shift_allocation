import re

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.common.constants import EMPLOYEE_SORT_FIELDS
from app.common.filtering import apply_filters
from app.common.pagination import apply_pagination
from app.common.searching import apply_search
from app.common.sorting import apply_sorting
from app.enums.employee_rank import EmployeeRank
from app.models.employee import Employee


# ==========================================================
# CREATE
# ==========================================================

def create(
    db: Session,
    employee: Employee,
) -> Employee:
    """
    Persist a new employee.
    """
    db.add(employee)
    return employee


# ==========================================================
# FIND
# ==========================================================

def get_by_employee_id(
    db: Session,
    employee_id: str,
) -> Employee | None:
    """
    Find employee by Business Employee ID.
    Example:
        ENG-000001
    """
    stmt = (
        select(Employee)
        .where(Employee.employee_id == employee_id)
    )

    return db.scalar(stmt)


def get_by_employee_code(
    db: Session,
    employee_code: str,
) -> Employee | None:
    """
    Find employee by immutable Employee Code.
    Example:
        EMP-000001
    """
    stmt = (
        select(Employee)
        .where(Employee.employee_code == employee_code)
    )

    return db.scalar(stmt)


def get_by_name_and_doj(
    db: Session,
    employee_name: str,
    date_of_joining,
) -> Employee | None:
    """
    Used for idempotent employee creation.
    """
    stmt = (
        select(Employee)
        .where(
            Employee.employee_name == employee_name,
            Employee.date_of_joining == date_of_joining,
        )
    )

    return db.scalar(stmt)


# ==========================================================
# SEQUENCE HELPERS
# ==========================================================

def get_last_employee_code(
    db: Session,
) -> int:
    """
    Returns latest employee code sequence.

    EMP-000025 -> 25
    """

    stmt = (
        select(Employee.employee_code)
        .order_by(Employee.id.desc())
        .limit(1)
    )

    last_code = db.scalar(stmt)

    if not last_code:
        return 0

    match = re.search(r"(\d+)$", last_code)

    if not match:
        return 0

    return int(match.group(1))


def get_last_employee_by_rank(
    db: Session,
    employee_rank: EmployeeRank,
) -> Employee | None:
    """
    Returns latest employee of a given rank.

    NOTE:
    This method will disappear once the Sequence table
    is fully implemented.
    """

    stmt = (
        select(Employee)
        .where(
            Employee.employee_rank == employee_rank.value
        )
        .order_by(Employee.id.desc())
        .limit(1)
    )

    return db.scalar(stmt)


# ==========================================================
# LIST
# ==========================================================

def list_employees(
    db: Session,
    page: int,
    page_size: int,
    search: str | None = None,
    department: str | None = None,
    active: bool | None = None,
    is_manager: bool | None = None,
    sort_by: str = "employee_name",
    sort_order: str = "asc",
) -> tuple[list[Employee], int]:
    """
    Returns paginated employee list.
    """

    stmt = select(Employee)

    stmt = apply_search(
        stmt=stmt,
        model=Employee,
        search=search,
        searchable_fields=(
            "employee_name",
            "employee_code",
            "employee_id",
        ),
    )

    stmt = apply_filters(
        stmt=stmt,
        model=Employee,
        department=department,
        active=active,
        is_manager=is_manager,
    )

    total_stmt = (
        select(func.count())
        .select_from(stmt.subquery())
    )

    total_records = db.scalar(total_stmt) or 0

    stmt = apply_sorting(
        stmt=stmt,
        model=Employee,
        allowed_fields=EMPLOYEE_SORT_FIELDS,
        sort_by=sort_by,
        sort_order=sort_order,
    )

    stmt = apply_pagination(
        stmt=stmt,
        page=page,
        page_size=page_size,
    )

    employees = db.scalars(stmt).all()

    return employees, total_records


# ==========================================================
# UPDATE
# ==========================================================

def update(
    db: Session,
    employee: Employee,
) -> Employee:
    """
    Persist employee updates.
    """
    db.add(employee)
    return employee


# ==========================================================
# DELETE
# ==========================================================

def delete(
    db: Session,
    employee: Employee,
) -> None:
    """
    Delete employee.
    """
    db.delete(employee)