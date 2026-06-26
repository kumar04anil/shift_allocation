from fastapi import HTTPException, status


def sort_items(
    items: list,
    sort_by: str,
    sort_order: str,
    allowed_fields: set[str],
):
    """
    Sort a list of objects by a given attribute.
    """

    if sort_by not in allowed_fields:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid sort field '{sort_by}'."
        )

    sort_order = sort_order.lower()

    if sort_order not in ("asc", "desc"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="sort_order must be 'asc' or 'desc'."
        )

    items.sort(
        key=lambda item: getattr(item, sort_by),
        reverse=(sort_order == "desc"),
    )

    return items