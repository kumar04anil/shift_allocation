from urllib import request

from certifi import where
from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app import db
from app.mappers.employee_mapper import to_employee_response
from app.models.employee import Employee
from app.repositories import employee_repository
from app.schemas.employee import (
    CreateEmployeeRequest,
    EmployeeListResponse,
    EmployeeResponse,
    UpdateEmployeeRequest,
)
from app.utils.id_generator import generate_employee_id
from app.enums.employee_rank import EmployeeRank
from app.services import business_id_service
from app.utils.id_generator import (
    generate_employee_code,
    generate_employee_id,
)


def create_employee(
    db: Session,
    request: CreateEmployeeRequest,
) -> Employee:
    """
    Create a new employee.

    If an employee with the same name and date of joining already exists,
    return the existing employee (idempotent behavior).
    """

    # ----------------------------------------------------
    # Idempotency Check
    # ----------------------------------------------------

    existing_employee = employee_repository.get_by_name_and_doj(
        db=db,
        employee_name=request.employee_name,
        date_of_joining=request.date_of_joining,
    )

    if existing_employee:
        return existing_employee

    # ----------------------------------------------------
    # Generate immutable Employee Code
    # ----------------------------------------------------

    employee_code_sequence = business_id_service.get_next_sequence(
        db=db,
        sequence_name="EMPLOYEE_CODE",
        prefix="EMP",
    )

    employee_code = generate_employee_code(
        sequence=employee_code_sequence,
    )

    # ----------------------------------------------------
    # Generate rank-based Employee ID
    # ----------------------------------------------------

    rank_prefix = request.employee_rank.value

    employee_sequence = business_id_service.get_next_sequence(
        db=db,
        sequence_name=f"EMPLOYEE_{rank_prefix}",
        prefix=rank_prefix,
    )

    employee_id = generate_employee_id(
        prefix=rank_prefix,
        sequence=employee_sequence,
    )

    employee = Employee(
        employee_id=employee_id,
        employee_code=employee_code,
        employee_name=request.employee_name,
        employee_rank=request.employee_rank.value,
        designation=request.designation,
        department=request.department,
        date_of_joining=request.date_of_joining,
        is_manager=request.is_manager,
        active=True,
    )

    try:
        employee_repository.create(
            db=db,
            employee=employee,
        )

        db.commit()
        db.refresh(employee)

        return employee

    except Exception:
        db.rollback()
        raise


def get_employees(
    db: Session,
    page: int,
    page_size: int,
    search: str | None,
    department: str |None,
    active: bool | None,
    is_manager: bool | None,
    sort_by: str = "employee_name",
    sort_order: str = "asc",
) -> EmployeeListResponse:

    employees, total_records = employee_repository.list_employees(
        db=db,
        page=page,
        page_size=page_size,
        search=search,
        department=department,
        active=active,
        is_manager=is_manager,
        sort_by=sort_by,
        sort_order=sort_order,
    )

    total_pages = (
        (total_records + page_size - 1)
        // page_size
    )

    return EmployeeListResponse(
        page=page,
        page_size=page_size,
        total_records=total_records,
        total_pages=total_pages,
        employees=[
            to_employee_response(employee)
            for employee in employees
        ],
    )

def get_employee_by_id(
    db: Session,
    employee_id: str,
) -> EmployeeResponse:

    employee = _get_employee_or_raise(
        db,
        employee_id,
    )

    return to_employee_response(employee)


def update_employee(
    db: Session,
    employee_id: str,
    request: UpdateEmployeeRequest,
) -> EmployeeResponse:
    """
    Update employee details.

    Note:
    - employee_code is immutable.
    - employee_id is immutable.
    - employee_rank cannot be updated from this API.
      Promotions will be handled by a dedicated Promotion API.
    """

    employee = _get_employee_or_raise(
        db,
        employee_id,
    )

    update_data = request.model_dump(
        exclude_unset=True,
    )

    # Immutable fields
    update_data.pop("employee_code", None)
    update_data.pop("employee_id", None)
    update_data.pop("employee_rank", None)

    for field, value in update_data.items():
        setattr(
            employee,
            field,
            value,
        )

    try:
        employee_repository.update(
            db,
            employee,
        )

        db.commit()
        db.refresh(employee)

        return to_employee_response(employee)

    except Exception:
        db.rollback()
        raise

def delete_employee(
    db: Session,
    employee_id: str,
) -> None:

    employee = _get_employee_or_raise(
        db,
        employee_id,
    )

    try:
        employee_repository.delete(
            db,
            employee,
        )

        db.commit()
    except Exception:
        db.rollback()
        raise


def _get_employee_or_raise(
    db: Session,
    employee_id: str,
) -> Employee:
    """
    Retrieve an employee by business ID or raise 404.
    """

    employee = employee_repository.get_by_id(
        db,
        employee_id,
    )

    if employee is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Employee '{employee_id}' not found.",
        )

    return employee