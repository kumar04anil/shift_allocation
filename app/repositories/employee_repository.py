from app.database.memory import employees
from app.models.employee import Employee


# Repository functions for managing Employee data in memory.
def get_all() -> list[Employee]:
    return employees

# Get an employee by their unique ID.
def get_by_id(employee_id: str) -> Employee | None:
    return next(
        (
            employee
            for employee in employees
            if employee.employee_id == employee_id
        ),
        None,
    )

# Get an employee by their unique employee code.
def get_by_employee_code(employee_code: str) -> Employee | None:
    return next(
        (
            employee
            for employee in employees
            if employee.employee_code.lower() == employee_code.lower()
        ),
        None,
    )

# Create a new employee and add them to the in-memory storage.
def create(employee: Employee) -> Employee:
    employees.append(employee)
    return employee

# Update an existing employee's information. Since we're using in-memory storage, the changes are reflected directly on the object.
def update(employee: Employee) -> Employee:
    # With in-memory storage, changes are already reflected because
    # we're modifying the existing object.
    return employee

# Delete an employee from the in-memory storage.
def exists(employee_code: str) -> bool:
    return get_by_employee_code(employee_code) is not None

# Get the total count of employees.by filter and pagination
def get_all() -> list[Employee]:
    return employees