from sqlalchemy import (
    Column,
    Date,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
)

from app.common.mixins import TimestampMixin
from app.db.base import Base


class Leave(
    Base,
    TimestampMixin,
):
    __tablename__ = "leaves"

    __table_args__ = (
        UniqueConstraint(
            "employee_id",
            "leave_date",
            name="uq_employee_leave_date",
        ),
    )

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    leave_id = Column(
        String(20),
        unique=True,
        nullable=False,
        index=True,
    )

    employee_id = Column(
        String(20),
        ForeignKey("employees.employee_id"),
        nullable=False,
        index=True,
    )

    leave_type = Column(
        String(20),
        nullable=False,
    )

    leave_date = Column(
        Date,
        nullable=False,
        index=True,
    )

    reason = Column(
        Text,
        nullable=True,
    )

    status = Column(
        String(20),
        nullable=False,
        default="PENDING",
    )

    approved_by = Column(
        String(20),
        nullable=True,
    )

    remarks = Column(
        Text,
        nullable=True,
    )