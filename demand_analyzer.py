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


def identify_top_hiring_companies(jobs):
    from collections import Counter

    companies = [
        job["company"]
        for job in jobs
        if job.get("company") != "Not specified"
    ]

    company_counts = Counter(companies)

    total_jobs = len(jobs)

    top_companies = []

    for company, count in company_counts.most_common(5):
        share = (count / total_jobs) * 100

        top_companies.append({
            "company": company,
            "job_count": count,
            "hiring_share": round(share, 2)
        })

    return top_companies


sample_jobs = [
    {"company": "Google"},
    {"company": "Google"},
    {"company": "Google"},
    {"company": "Microsoft"},
    {"company": "Amazon"}
]

result = identify_top_hiring_companies(sample_jobs)

for company in result:
    print(company) 
