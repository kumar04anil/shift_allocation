from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.employee import (
    CreateEmployeeRequest,
    UpdateEmployeeRequest,
    EmployeeResponse,
    EmployeeListResponse,
)
from app.services import employee_service


router = APIRouter(
    prefix="/api/v1/employees",
    tags=["Employees"],
)


# Create a new employee
@router.post(
    "",
    response_model=EmployeeResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_employee(
    request: CreateEmployeeRequest,
    db: Session = Depends(get_db),
):
    return employee_service.create_employee(
        db,
        request,
    )


# Get employees with filtering, sorting and pagination
@router.get(
    "",
    response_model=EmployeeListResponse,
    status_code=status.HTTP_200_OK,
)
def get_employees(
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=10, ge=1, le=100),
    search: str | None = Query(default=None),
    department: str | None = Query(default=None),
    active: bool | None = Query(default=None),
    is_manager: bool | None = Query(default=None),
    sort_by: str = Query(default="employee_name"),
    sort_order: str = Query(default="asc"),
    db: Session = Depends(get_db),
):
    return employee_service.get_employees(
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


# Get employee by ID
@router.get(
    "/{employee_id}",
    response_model=EmployeeResponse,
    status_code=status.HTTP_200_OK,
)
def get_employee(
    employee_id: str,
    db: Session = Depends(get_db),
):
    return employee_service.get_employee_by_id(
        db,
        employee_id,
    )


# Update employee
@router.patch(
    "/{employee_id}",
    response_model=EmployeeResponse,
    status_code=status.HTTP_200_OK,
)
def update_employee(
    employee_id: str,
    request: UpdateEmployeeRequest,
    db: Session = Depends(get_db),
):
    return employee_service.update_employee(
        db,
        employee_id,
        request,
    )


# Delete employee
@router.delete(
    "/{employee_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_employee(
    employee_id: str,
    db: Session = Depends(get_db),
):
    employee_service.delete_employee(
        db,
        employee_id,
    )