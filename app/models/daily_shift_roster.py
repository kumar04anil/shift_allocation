class DailyShiftRoster(BaseModel):
    roster_date: date

    shift_code: str

    employee_id: str

    is_manager: bool

    is_shift_incharge: bool