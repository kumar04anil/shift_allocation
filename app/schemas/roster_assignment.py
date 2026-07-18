from datetime import date, datetime

from pydantic import BaseModel, ConfigDict


class CreateRosterAssignmentRequest(BaseModel):
    roster_id: str
    employee_id: str
    shift_id: str
    assignment_date: date
    is_leave: bool = False
    is_week_off: bool = False
    remarks: str | None = None


class UpdateRosterAssignmentRequest(BaseModel):
    is_leave: bool | None = None
    is_week_off: bool | None = None
    remarks: str | None = None


class RosterAssignmentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    assignment_id: str
    roster_id: str
    employee_id: str
    shift_id: str
    assignment_date: date
    is_leave: bool
    is_week_off: bool
    remarks: str | None

    created_at: datetime
    updated_at: datetime


class RosterAssignmentListResponse(BaseModel):
    page: int
    page_size: int
    total_records: int
    total_pages: int

    assignments: list[RosterAssignmentResponse]