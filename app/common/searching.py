def search_items(
    items: list,
    search: str,
    fields: list[str],
):
    """
    Search a list of objects by specified string fields.
    """

    if not search:
        return items

    search = search.strip().lower()

    return [
        item
        for item in items
        if any(
            search in str(getattr(item, field)).lower()
            for field in fields
        )
    ]