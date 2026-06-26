from pydantic import BaseModel

class EmployeeShiftHistory(BaseModel):
    employee_id: str

    year: int
    week_no: int

    shift_code: str