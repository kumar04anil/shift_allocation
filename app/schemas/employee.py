from datetime import date
from pydantic import BaseModel

class CreateEmployeeRequest(BaseModel):
    employee_code: str
    employee_name: str

    designation: str
    department: str

    date_of_joining: date

    is_manager: bool = False

class UpdateEmployeeRequest(BaseModel):
    employee_name: str | None = None

    designation: str | None = None

    department: str | None = None

    is_manager: bool | None = None

    active: bool | None = None


class EmployeeResponse(BaseModel):
    employee_id: str

    employee_code: str
    employee_name: str

    designation: str
    department: str

    date_of_joining: date

    is_manager: bool

    active: bool

class EmployeeListResponse(BaseModel):
    page: int
    page_size: int
    total_records: int
    total_pages: int
    employees: list[EmployeeResponse]