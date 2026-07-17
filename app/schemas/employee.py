from datetime import date
from pydantic import BaseModel, ConfigDict

from app.enums.employee_rank import EmployeeRank

class CreateEmployeeRequest(BaseModel):
    employee_name: str
    employee_rank: EmployeeRank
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
    
    date_of_joining: date | None = None


class EmployeeResponse(BaseModel):
    employee_id: str
    employee_code: str
    employee_name: str
    employee_rank: EmployeeRank
    designation: str
    department: str
    date_of_joining: date
    is_manager: bool
    active: bool
    model_config = ConfigDict(from_attributes=True)

class EmployeeListResponse(BaseModel):
    page: int
    page_size: int
    total_records: int
    total_pages: int
    employees: list[EmployeeResponse]