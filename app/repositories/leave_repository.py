from datetime import date

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.leave import Leave


def create(
    db: Session,
    leave: Leave,
) -> Leave:
    db.add(leave)
    db.flush()
    return leave


def get_by_leave_id(
    db: Session,
    leave_id: str,
) -> Leave | None:

    stmt = (
        select(Leave)
        .where(
            Leave.leave_id == leave_id,
        )
    )

    return db.scalar(stmt)


def get_by_employee_and_date(
    db: Session,
    employee_id: str,
    leave_date: date,
) -> Leave | None:

    stmt = (
        select(Leave)
        .where(
            Leave.employee_id == employee_id,
            Leave.leave_date == leave_date,
        )
    )

    return db.scalar(stmt)


def list_leaves(
    db: Session,
) -> list[Leave]:

    stmt = (
        select(Leave)
        .order_by(
            Leave.leave_date.desc(),
        )
    )

    return list(
        db.scalars(stmt).all()
    )


def update(
    db: Session,
    leave: Leave,
) -> Leave:

    db.add(leave)
    db.flush()

    return leave


def delete(
    db: Session,
    leave: Leave,
) -> None:

    db.delete(leave)
    db.flush()