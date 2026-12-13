def broaden_search(job_role):
    """
    Generate broader job titles for another search.
    """

    broader_titles = {
        "python developer": [
            "Software Developer",
            "Developer"
        ],
        "frontend developer": [
            "Software Developer",
            "Developer"
        ],
        "backend developer": [
            "Software Developer",
            "Developer"
        ],
        "ai engineer": [
            "Software Developer",
            "Developer"
        ]
    }

    role = job_role.lower().strip()

    return broader_titles.get(role, ["Developer"])

def can_retry(retry_count, max_retries=2):
    """
    Check whether another search retry is allowed.
    """

    if retry_count < max_retries:
        return True

    return False

def get_next_search_title(job_role, retry_count):
    """
    Get the next broader job title.
    """

    broader_titles = broaden_search(job_role)

    if can_retry(retry_count) and retry_count < len(broader_titles):
        return broader_titles[retry_count]

    return None
