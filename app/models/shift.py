from sqlalchemy import Boolean, Column, Integer, String, Time

from app.db.base import Base


class Shift(Base):
    __tablename__ = "shifts"

    id = Column(Integer, primary_key=True, index=True)

    shift_id = Column(String(20), unique=True, nullable=False, index=True)

    shift_code = Column(String(20), unique=True, nullable=False)

    shift_name = Column(String(100), unique=True, nullable=False)

    start_time = Column(Time, nullable=False)

    end_time = Column(Time, nullable=False)

    handover_duration_minutes = Column(Integer, nullable=False)

    minimum_staff = Column(Integer, nullable=False)

    maximum_staff = Column(Integer, nullable=False)

    allow_overtime = Column(Boolean, default=False, nullable=False)

    active = Column(Boolean, default=True, nullable=False)