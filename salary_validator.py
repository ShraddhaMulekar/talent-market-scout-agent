
def validate_salary(salary_min, salary_max):
    """
    Check whether salary information is valid.
    """

    if salary_min is None or salary_max is None:
        return "Incomplete"

    if salary_min <= 0 or salary_max <= 0:
        return "Missing"

    if salary_min > salary_max:
        return "Invalid"

    # Flag unusually low salary values
    if salary_min < 1000:
        return "Suspicious"

    return "Valid"
