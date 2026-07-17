from datetime import time

from pydantic import BaseModel, ConfigDict


class CreateShiftRequest(BaseModel):
    shift_code: str
    shift_name: str
    start_time: time
    end_time: time
    handover_duration_minutes: int
    minimum_staff: int
    maximum_staff: int
    allow_overtime: bool


class UpdateShiftRequest(BaseModel):
    shift_name: str | None = None
    start_time: time | None = None
    end_time: time | None = None
    handover_duration_minutes: int | None = None
    minimum_staff: int | None = None
    maximum_staff: int | None = None
    allow_overtime: bool | None = None
    active: bool | None = None
    shift_code: str | None = None


class ShiftResponse(BaseModel):
    shift_id: str
    shift_code: str
    shift_name: str
    start_time: time
    end_time: time
    handover_duration_minutes: int
    minimum_staff: int
    maximum_staff: int
    allow_overtime: bool
    active: bool

    model_config = ConfigDict(from_attributes=True)


class ShiftListResponse(BaseModel):
    page: int
    page_size: int
    total_records: int
    total_pages: int
    shifts: list[ShiftResponse]