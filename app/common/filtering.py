def filter_items(
    items: list,
    **filters,
):
    """
    Generic equality filtering.
    """

    result = items

    for field, value in filters.items():

        if value is None:
            continue

        result = [
            item
            for item in result
            if getattr(item, field) == value
        ]

    return result