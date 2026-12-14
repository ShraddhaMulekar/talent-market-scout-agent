from backend.agent.jobs_tool import search_jobs
from backend.agent.job_cleaner import clean_job, remove_duplicate_jobs
from backend.agent.job_variants import generate_job_variants
from backend.agent.location_planner import plan_location
from backend.agent.date_planner import plan_date_range
from backend.agent.search_checker import check_enough_jobs
from backend.agent.search_broadener import get_next_search_title
from backend.agent.salary_validator import validate_salary
from backend.agent.salary_analyzer import calculate_salary_statistics
from backend.agent.demand_analyzer import (
    analyze_job_demand,
    identify_top_hiring_companies
)
from backend.agent.skill_analyzer import analyze_required_skills
from backend.agent.insight_generator import generate_market_insights
from backend.agent.report_generator import generate_market_report
from backend.agent.report_saver import save_market_report

def run_market_research(job_role, requested_location, llm):
    """
    Run the complete talent market research pipeline.
    """

    # Prepare location
    location_plan = plan_location(requested_location)
    search_location = location_plan["location"]

    # Prepare date range
    date_plan = plan_date_range(days=30)

    # Generate related job titles
    variants = generate_job_variants(job_role)

    # Store retrieved jobs
    all_jobs = []

    # Search for jobs
    for title in variants:
        print(f"Searching for: {title}")

        result = search_jobs.invoke({
            "job_role": title,
            "location": search_location
        })

        if result.get("error"):
            print("Search Error:", result["error"])
            continue

        all_jobs.extend(result.get("results", []))

    # Clean and remove duplicates
    cleaned_jobs = [clean_job(job) for job in all_jobs]
    unique_jobs = remove_duplicate_jobs(cleaned_jobs)

    # Broaden search if not enough jobs are found
    retry_count = 0

    while not check_enough_jobs(unique_jobs):

        next_title = get_next_search_title(job_role, retry_count)

        if next_title is None:
            print("Maximum search retries reached.")
            break

        print(f"Broadening search: {next_title}")

        result = search_jobs.invoke({
            "job_role": next_title,
            "location": search_location
        })

        retry_count += 1

        if result.get("error"):
            print("Search Error:", result["error"])
            continue

        all_jobs.extend(result.get("results", []))

        cleaned_jobs = [clean_job(job) for job in all_jobs]
        unique_jobs = remove_duplicate_jobs(cleaned_jobs)


    # Analyse required skills
    required_skills = analyze_required_skills(unique_jobs)

    # Generate market insights
    market_insights = generate_market_insights(required_skills)

    # Analyse job demand
    demand_analysis = analyze_job_demand(unique_jobs)

    # Identify top hiring companies
    top_hiring_companies = identify_top_hiring_companies(unique_jobs)

    # Validate salary information
    for job in unique_jobs:
        job["salary_status"] = validate_salary(
            job["salary_min"],
            job["salary_max"]
        )

    # Calculate salary statistics
    salary_statistics = calculate_salary_statistics(unique_jobs)


    # Prepare market data
    market_data = {
        "total_jobs": len(unique_jobs),
        "required_skills": required_skills,
        "salary_statistics": salary_statistics,
        "top_companies": top_hiring_companies,
        "demand_analysis": demand_analysis,
        "market_insights": market_insights,
        "run_notes": [
            f"Job role: {job_role}",
            f"Location: {requested_location}",
            f"Jobs analysed: {len(unique_jobs)}",
            f"Search retries: {retry_count}",
            f"Date range: {date_plan['start_date']} to {date_plan['end_date']}",
            "Salary statistics use postings with valid salary information."
        ]
    }

    # Generate structured market report
    final_report = generate_market_report(llm, market_data)

    # Save report files
    saved_files = save_market_report(final_report)


    return {
        "job_role": job_role,
        "requested_location": requested_location,
        "location_plan": location_plan,
        "date_plan": date_plan,
        "all_jobs": all_jobs,
        "unique_jobs": unique_jobs,
        "retry_count": retry_count,
        "market_data": market_data,
        "final_report": final_report.model_dump(),
        "saved_files": saved_files,
    }