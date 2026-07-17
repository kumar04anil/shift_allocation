from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.business_id_sequence import BusinessIdSequence
from app.repositories import business_id_sequence_repository


def get_next_sequence(
    db: Session,
    sequence_name: str,
    prefix: str,
) -> int:
    """
    Returns the next sequence number for a business entity.

    Uses SELECT ... FOR UPDATE to guarantee uniqueness.
    """

    sequence = business_id_sequence_repository.get_by_sequence_name(
        db=db,
        sequence_name=sequence_name,
    )

    if sequence is None:

        sequence = BusinessIdSequence(
            sequence_name=sequence_name,
            prefix=prefix,
            current_value=1,
        )

        business_id_sequence_repository.create(
            db=db,
            sequence=sequence,
        )

        return 1

    sequence.current_value += 1

    business_id_sequence_repository.update(
        db=db,
        sequence=sequence,
    )

    return sequence.current_value