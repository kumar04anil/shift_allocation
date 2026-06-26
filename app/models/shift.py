from pydantic import BaseModel

class Shift(BaseModel):
    shift_code: str
    shift_name: str
    start_time: str
    end_time: str