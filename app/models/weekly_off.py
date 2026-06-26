from datetime import date

class WeeklyOff(BaseModel):
    employee_id: str
    off_date: date