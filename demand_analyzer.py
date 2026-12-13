from collections import Counter


def analyze_job_demand(jobs):

    total_jobs = len(jobs)

    companies = [
        job["company"]
        for job in jobs
        if job.get("company") != "Not specified"
    ]

    locations = [
        job["location"]
        for job in jobs
        if job.get("location") != "Not specified"
    ]

    top_companies = Counter(companies).most_common(5)

    location_distribution = Counter(locations)

    return {
        "total_jobs": total_jobs,
        "top_companies": top_companies,
        "location_distribution": dict(location_distribution)
    }
