import math


def paginate(items: list, page: int, page_size: int):
    """
    Paginate a list of items.

    Returns:
        page_items,
        total_records,
        total_pages
    """

    total_records = len(items)

    total_pages = (
        math.ceil(total_records / page_size)
        if total_records
        else 1
    )

    start = (page - 1) * page_size
    end = start + page_size

    page_items = items[start:end]

    return page_items, total_records, total_pages