def plan_location(location):
    """
    Prepare the location for job searching.
    """

    location = location.strip()

    search_plan = {
        "location": location,
        "country": "India"
    }

    return search_plan