def check_enough_jobs(jobs, minimum_jobs=20):
    """
    Check whether enough job postings were collected.
    """

    job_count = len(jobs)

    if job_count >= minimum_jobs:
        return True

    return False