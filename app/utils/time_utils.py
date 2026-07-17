from datetime import datetime, timedelta, time


def shift_duration_minutes(
    start_time: time,
    end_time: time,
) -> int:
    """
    Calculate the duration of a shift in minutes.
    Supports overnight shifts (e.g. 22:00 -> 06:00).
    """

    today = datetime.today().date()

    start = datetime.combine(today, start_time)
    end = datetime.combine(today, end_time)

    if end <= start:
        end += timedelta(days=1)

    return int((end - start).total_seconds() / 60)