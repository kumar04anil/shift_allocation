from datetime import date, datetime
from typing import Optional

from pydantic import BaseModel


class CreateLeaveRequest(BaseModel):
    employee_id: str
    leave_type: str
    leave_date: date
    reason: Optional[str] = None


class UpdateLeaveRequest(BaseModel):
    leave_type: Optional[str] = None
    leave_date: Optional[date] = None
    reason: Optional[str] = None
    status: Optional[str] = None
    approved_by: Optional[str] = None
    remarks: Optional[str] = None


class LeaveResponse(BaseModel):
    leave_id: str
    employee_id: str
    leave_type: str
    leave_date: date
    reason: Optional[str]
    status: str
    approved_by: Optional[str]
    remarks: Optional[str]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class LeaveListResponse(BaseModel):
    page: int
    page_size: int
    total_records: int
    total_pages: int
    leaves: list[LeaveResponse]