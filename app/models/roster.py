from datetime import datetime

from sqlalchemy import (
    Column,
    Date,
    DateTime,
    Integer,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.orm import relationship

from app.db.base import Base
from app.enums.roster import RosterStatus


class Roster(Base):
    __tablename__ = "rosters"

    __table_args__ = (
        UniqueConstraint(
            "roster_date",
            name="uq_roster_date",
        ),
    )

    id = Column(Integer, primary_key=True, index=True)

    roster_id = Column(
        String(20),
        unique=True,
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
        default=RosterStatus.DRAFT.value,
        index=True,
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

    assignments = relationship(
        "RosterAssignment",
        back_populates="roster",
        cascade="all, delete-orphan",
    )