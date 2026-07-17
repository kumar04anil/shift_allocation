from datetime import date
from pydantic import BaseModel
from app.db.base import Base


class ApplyLeaveRequest(BaseModel):
    employee_id: str

    leave_date: date

    reason: str

class LeaveResponse(BaseModel):
    leave_id: str

    employee_id: str

    leave_date: date

    reason: str

    status: str