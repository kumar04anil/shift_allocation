from datetime import date, datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict

from app.enums.roster import AssignmentStatus, RosterStatus


class CreateRosterRequest(BaseModel):
    shift_id: str
    roster_date: date
    remarks: Optional[str] = None


class UpdateRosterRequest(BaseModel):
    remarks: Optional[str] = None
    status: RosterStatus | None = None


class RosterResponse(BaseModel):
    roster_id: str
    shift_id: str
    roster_date: date

    status: RosterStatus
    version: int

    remarks: Optional[str]

    created_at: datetime
    updated_at: datetime

    published_at: datetime | None = None
    locked_at: datetime | None = None
    completed_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)


class RosterListResponse(BaseModel):
    page: int
    page_size: int
    total_records: int
    total_pages: int
    rosters: list[RosterResponse]


class CreateAssignmentRequest(BaseModel):
    employee_id: str
    remarks: Optional[str] = None


class UpdateAssignmentRequest(BaseModel):
    status: AssignmentStatus | None = None
    remarks: Optional[str] = None
    check_in: datetime | None = None
    check_out: datetime | None = None
    worked_hours: int | None = None
    overtime_hours: int | None = None
    replacement_for: str | None = None


class AssignmentResponse(BaseModel):
    assignment_id: str
    roster_id: str
    employee_id: str

    status: AssignmentStatus

    assigned_at: datetime

    assigned_by: str | None = None
    remarks: Optional[str] = None

    check_in: datetime | None = None
    check_out: datetime | None = None
    worked_hours: int | None = None
    overtime_hours: int | None = None
    replacement_for: str | None = None

    model_config = ConfigDict(from_attributes=True)


class AssignmentListResponse(BaseModel):
    page: int
    page_size: int
    total_records: int
    total_pages: int
    assignments: list[AssignmentResponse]