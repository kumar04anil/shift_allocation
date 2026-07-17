from app.models.employee import Employee
from app.schemas.employee import EmployeeResponse


def to_employee_response(employee: Employee) -> EmployeeResponse:
    return EmployeeResponse(
        employee_id=employee.employee_id,
        employee_code=employee.employee_code,
        employee_name=employee.employee_name,
        employee_rank=employee.employee_rank,
        designation=employee.designation,
        department=employee.department,
        date_of_joining=employee.date_of_joining,
        is_manager=employee.is_manager,
        active=employee.active,
    )