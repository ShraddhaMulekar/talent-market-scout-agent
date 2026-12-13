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

    return "Valid"

print(validate_salary(300000, 600000))
print(validate_salary(500000, 300000))
print(validate_salary(None, 500000))
print(validate_salary(0, 0))