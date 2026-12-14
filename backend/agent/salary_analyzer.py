def calculate_salary_statistics(jobs):
    salaries = []

    for job in jobs:
        if job.get("salary_status") != "Valid":
            continue

        salary_min = job["salary_min"]
        salary_max = job["salary_max"]

        average_salary = (salary_min + salary_max) / 2

        salaries.append(average_salary)

    if not salaries:
        return {
            "minimum": None,
            "maximum": None,
            "average": None,
            "median": None
        }

    salaries.sort()

    count = len(salaries)
    middle = count // 2

    if count % 2 == 0:
        median = (salaries[middle - 1] + salaries[middle]) / 2
    else:
        median = salaries[middle]

    return {
        "minimum": min(salaries),
        "maximum": max(salaries),
        "average": sum(salaries) / count,
        "median": median
    }