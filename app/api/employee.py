from fastapi import APIRouter, Query, status
from app.services import employee_service
from app.schemas.employee import (
    CreateEmployeeRequest,
    UpdateEmployeeRequest,
    EmployeeResponse,
    EmployeeListResponse
)


router = APIRouter(
    prefix="/api/v1/employees",
    tags=["Employees"]
)


# Create a new employee
@router.post("", response_model=EmployeeResponse, status_code=status.HTTP_201_CREATED)
def create_employee(request: CreateEmployeeRequest):
    return employee_service.create_employee(request)


# Get employee by filter and pagination
@router.get("", response_model=EmployeeListResponse, status_code=status.HTTP_200_OK)
def get_employees(
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=10, ge=1, le=100),
    search: str | None = Query(default=None),
    department: str | None = Query(default=None),
    active: bool | None = Query(default=None),
    is_manager: bool | None = Query(default=None),
    sort_by: str = Query(default="employee_name"),
    sort_order: str = Query(default="asc")
):
    return employee_service.get_employees(
        page=page,
        page_size=page_size,
        search=search,
        department=department,
        active=active,
        is_manager=is_manager,
        sort_by=sort_by,
        sort_order=sort_order,
    )


# get employee by id
@router.get("/{employee_id}", response_model=EmployeeResponse, status_code=status.HTTP_200_OK)
def get_employee(employee_id: str):
    return employee_service.get_employee(employee_id)


# update employee by id
@router.patch("/{employee_id}", response_model=EmployeeResponse, status_code=status.HTTP_200_OK)
def update_employee(
    employee_id: str,
    request: UpdateEmployeeRequest
):
    return employee_service.update_employee(
        employee_id,
        request
        )



    