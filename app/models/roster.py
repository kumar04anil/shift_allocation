from datetime import datetime

from sqlalchemy import (
    Column,
    Date,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.orm import relationship

from app.db.base import Base
from app.enums.roster import AssignmentStatus, RosterStatus


class Roster(Base):
    __tablename__ = "rosters"

    __table_args__ = (
        UniqueConstraint(
            "shift_id",
            "roster_date",
            name="uq_shift_roster_date",
        ),
    )

    id = Column(Integer, primary_key=True, index=True)

    roster_id = Column(
        String(20),
        unique=True,
        nullable=False,
        index=True,
    )

    shift_id = Column(
        String(20),
        ForeignKey("shifts.shift_id"),
        nullable=False,
        index=True,
    )

    roster_date = Column(
        Date,
        nullable=False,
        index=True,
    )

    status = Column(
        String(20),
        nullable=False,
        index=True,
        default=RosterStatus.DRAFT.value,
    )

    version = Column(
        Integer,
        nullable=False,
        default=1,
    )

    remarks = Column(
        Text,
        nullable=True,
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )

    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )

    published_at = Column(
        DateTime,
        nullable=True,
    )

    locked_at = Column(
        DateTime,
        nullable=True,
    )

    completed_at = Column(
        DateTime,
        nullable=True,
    )

    shift = relationship("Shift")

    assignments = relationship(
        "RosterAssignment",
        back_populates="roster",
        cascade="all, delete-orphan",
    )