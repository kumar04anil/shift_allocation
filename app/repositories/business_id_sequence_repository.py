from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.business_id_sequence import BusinessIdSequence


def get_by_sequence_name(
    db: Session,
    sequence_name: str,
) -> BusinessIdSequence | None:
    """
    Retrieve a sequence row using row-level locking.

    This prevents duplicate IDs during concurrent requests.
    """

    stmt = (
        select(BusinessIdSequence)
        .where(
            BusinessIdSequence.sequence_name == sequence_name
        )
        .with_for_update()
    )

    return db.scalar(stmt)


def create(
    db: Session,
    sequence: BusinessIdSequence,
) -> BusinessIdSequence:

    db.add(sequence)

    return sequence


def update(
    db: Session,
    sequence: BusinessIdSequence,
) -> BusinessIdSequence:

    db.add(sequence)

    return sequence