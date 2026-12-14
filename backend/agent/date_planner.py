
from datetime import date, timedelta


def plan_date_range(days=30):
    """
    Prepare a date range for job searching.
    """

    end_date = date.today()
    start_date = end_date - timedelta(days=days)

    date_plan = {
        "start_date": start_date.isoformat(),
        "end_date": end_date.isoformat(),
        "days": days
    }

    return date_plan
