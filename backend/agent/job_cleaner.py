
def clean_job(job):
    """
    Convert one Adzuna job into a simple format.
    """

    cleaned_job = {
        "id": job.get("id"),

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


def remove_duplicate_jobs(jobs):
    """
    Remove jobs that have the same ID.
    """

    unique_jobs = []
    seen_ids = set()

    for job in jobs:
        job_id = job.get("id")

        if job_id is None:
            unique_jobs.append(job)
            continue

        if job_id not in seen_ids:
            unique_jobs.append(job)
            seen_ids.add(job_id)

    return unique_jobs
