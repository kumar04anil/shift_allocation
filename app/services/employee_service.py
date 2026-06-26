
from app.models.employee import Employee
from app.repositories import employee_repository
from fastapi import HTTPException, status

from app.schemas.employee import EmployeeResponse, EmployeeListResponse, CreateEmployeeRequest, UpdateEmployeeRequest
from app.common.constants import EMPLOYEE_SORT_FIELDS
from app.utils.id_generator import generate_employee_id
from app.common.pagination import paginate
from app.common.sorting import sort_items
from app.common.searching import search_items
from app.common.filtering import filter_items
from app.mappers.employee_mapper import to_employee_response

def create_employee(request: CreateEmployeeRequest) -> EmployeeResponse:
    """Create a new employee after validating business rules."""

    if employee_repository.exists(request.employee_code):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Employee with code '{request.employee_code}' already exists."
        )

    employee = Employee(
        employee_id=generate_employee_id(employee_repository.count() + 1),
        employee_code=request.employee_code,
        employee_name=request.employee_name,
        designation=request.designation,
        department=request.department,
        date_of_joining=request.date_of_joining,
        is_manager=request.is_manager,
        active=True
    )

    employee = employee_repository.create(employee)
    return to_employee_response(employee)


def get_employees(
    page: int,
    page_size: int,
    search: str | None,
    department: str | None,
    active: bool | None,
    is_manager: bool | None,
    sort_by: str = "employee_name",
    sort_order: str = "asc"
) -> EmployeeListResponse:
    """Retrieve employees based on filters, pagination, and sorting."""

    filtered_employees = employee_repository.get_all()

    # Search
    if search:
        #search = search.strip().lower()
        filtered_employees = search_items(
            filtered_employees, 
            search,
            [
                "employee_name",
                "employee_code",
            ],  
        )

    # Department filter
    if department:
        filtered_employees = _department_filter(
            filtered_employees, 
            department,
            )

    # Active and Manager filters
    filtered_employees = filter_items(
        filtered_employees,
        active=active,
        is_manager=is_manager,
    )

    # Sorting
    filtered_employees = sort_items(
        filtered_employees,
        sort_by,
        sort_order,
        EMPLOYEE_SORT_FIELDS,
    )

    # Pagination
    paged_employees, total_records, total_pages = paginate(
        filtered_employees,
        page,
        page_size,
    )

    return EmployeeListResponse(
        page=page,
        page_size=page_size,
        total_records=total_records,
        total_pages=total_pages,
        employees=[
            to_employee_response(employee)
            for employee in paged_employees
        ],
    )

def _department_filter(
    employees: list[Employee],
    department: str,
) -> list[Employee]:
    """Filter employees by department."""

    return [
        employee
        for employee in employees
        if employee.department.lower() == department.lower()
    ]


def get_employee(employee_id: str) -> EmployeeResponse:
    """Retrieve an employee by ID."""
    employee = _get_employee_or_raise(employee_id)
    return to_employee_response(employee)


def update_employee(employee_id: str, request : UpdateEmployeeRequest) -> EmployeeResponse:
    """Update an existing employee's information."""
    employee = _get_employee_or_raise(employee_id)
    update_data = request.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(employee, field, value)

    return to_employee_response(employee_repository.update(employee))


def _get_employee_or_raise(employee_id: str) -> Employee:
    """Retrieve an employee by ID or raise a 404 error if not found."""
    employee = employee_repository.get_by_id(employee_id)

    if employee is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Employee with ID '{employee_id}' not found."
        )

    return employee