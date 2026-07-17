from app.models.shift import Shift
from app.schemas.shift import ShiftResponse


def to_shift_response(shift: Shift) -> ShiftResponse:
    return ShiftResponse(
        shift_id=shift.shift_id,
        shift_code=shift.shift_code,
        shift_name=shift.shift_name,
        start_time=shift.start_time,
        end_time=shift.end_time,
        handover_duration_minutes=shift.handover_duration_minutes,
        minimum_staff=shift.minimum_staff,
        maximum_staff=shift.maximum_staff,
        allow_overtime=shift.allow_overtime,
        active=shift.active,
    )