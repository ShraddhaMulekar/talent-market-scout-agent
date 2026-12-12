
def clean_job(job):
    """
    Convert one Adzuna job into a simple format.
    """

    cleaned_job = {
        "title": job.get("title", "Not specified"),

        "company": job.get("company", {}).get(
            "display_name", "Not specified"
        ),

        "location": job.get("location", {}).get(
            "display_name", "Not specified"
        ),

        "salary_min": job.get("salary_min"),

        "salary_max": job.get("salary_max")
    }

    return cleaned_job