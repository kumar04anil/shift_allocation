from sqlalchemy import (
    Boolean,
    Column,
    Date,
    ForeignKey,
    Integer,
    String,
    Text,
)
from sqlalchemy.orm import relationship
from app.common.mixins import TimestampMixin
from app.db.base import Base


class RosterAssignment(
    Base,
    TimestampMixin,
):
    __tablename__ = "roster_assignments"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    assignment_id = Column(
        String(20),
        unique=True,
        nullable=False,
        index=True,
    )

    roster_id = Column(
        String(20),
        ForeignKey("rosters.roster_id"),
        nullable=False,
        index=True,
    )

    employee_id = Column(
        String(20),
        ForeignKey("employees.employee_id"),
        nullable=False,
        index=True,
    )

    shift_id = Column(
        String(20),
        ForeignKey("shifts.shift_id"),
        nullable=False,
        index=True,
    )

    assignment_date = Column(
        Date,
        nullable=False,
        index=True,
    )

    is_leave = Column(
        Boolean,
        nullable=False,
        default=False,
    )

    is_week_off = Column(
        Boolean,
        nullable=False,
        default=False,
    )

    remarks = Column(
        Text,
        nullable=True,
    )

    roster = relationship(
        "Roster",
        back_populates="assignments",
    )

    employee = relationship(
        "Employee",
    )

    shift = relationship(
        "Shift",
    )