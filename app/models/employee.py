from datetime import date
from pydantic import BaseModel

class Employee(BaseModel):
    employee_id: str
    employee_code: str
    employee_name: str

    designation: str
    department: str

    date_of_joining: date

    is_manager: bool = False

    active: bool = True