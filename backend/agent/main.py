import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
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
load_dotenv()

api_key = os.getenv("LLM_API_KEY")

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=api_key
)

llm_with_tools = llm.bind_tools([search_jobs])

response = llm_with_tools.invoke(
    "Find developer jobs in Pune using the search_jobs tool."
)

print("Tool Calls:", response.tool_calls)

# Get the tool call requested by Gemini
# Get the role and location selected by Gemini
job_role = response.tool_calls[0]["args"]["job_role"]
requested_location = response.tool_calls[0]["args"]["location"]

# Prepare location for job searching
location_plan = plan_location(requested_location)

search_location = location_plan["location"]

print("Location Plan:", location_plan)

# Prepare date range for job searching
date_plan = plan_date_range(days=30)

print("Date Plan:", date_plan)

# Generate related job titles
variants = generate_job_variants(job_role)

# Store jobs from all searches
all_jobs = []

# Initial job search
for title in variants:
    print(f"\nSearching for: {title}")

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


# Check whether enough jobs were found
retry_count = 0

while not check_enough_jobs(unique_jobs):

    next_title = get_next_search_title(job_role, retry_count)

    if next_title is None:
        print("Maximum search retries reached.")
        break

    print(f"\nBroadening search: {next_title}")

    result = search_jobs.invoke({
        "job_role": next_title,
        "location": search_location
    })

    retry_count += 1

    if result.get("error"):
        print("Search Error:", result["error"])
        continue

    # Add newly found jobs
    all_jobs.extend(result.get("results", []))

    # Clean and remove duplicates again
    cleaned_jobs = [clean_job(job) for job in all_jobs]
    unique_jobs = remove_duplicate_jobs(cleaned_jobs)

# Clean all retrieved jobs
cleaned_jobs = [
    clean_job(job)
    for job in all_jobs
]

# Remove duplicate jobs
unique_jobs = remove_duplicate_jobs(cleaned_jobs)

# Analyse required skills
required_skills = analyze_required_skills(unique_jobs)

print("\nTop Required Skills:")

market_insights = generate_market_insights(required_skills)

print("\nMarket Insights:")

for insight in market_insights:
    print(
        insight["insight"],
        "| Confidence:", insight["confidence"],
        "| Job Count:", insight["job_count"]
    )

for skill, count in required_skills:
    print(skill, ":", count, "job postings")

# Analyse job demand
demand_analysis = analyze_job_demand(unique_jobs)

# Identify top hiring companies
top_hiring_companies = identify_top_hiring_companies(unique_jobs)

print("\nTop Hiring Companies with Hiring Share:")

for company in top_hiring_companies:
    print(
        company["company"],
        "| Jobs:", company["job_count"],
        "| Hiring Share:", company["hiring_share"], "%"
    )

print("\nJob Demand Analysis:")
print("Total Jobs:", demand_analysis["total_jobs"])

print("\nTop Hiring Companies:")
for company, count in demand_analysis["top_companies"]:
    print(company, ":", count)

print("\nLocation Distribution:")
for location, count in demand_analysis["location_distribution"].items():
    print(location, ":", count)

# Validate salary information
for job in unique_jobs:
    salary_status = validate_salary(
        job["salary_min"],
        job["salary_max"]
    )

    job["salary_status"] = salary_status

print("\nSalary Validation Results:")

# Calculate salary statistics
salary_statistics = calculate_salary_statistics(unique_jobs)

print("\nSalary Statistics:")
print("Minimum Salary:", salary_statistics["minimum"])
print("Maximum Salary:", salary_statistics["maximum"])
print("Average Salary:", salary_statistics["average"])
print("Median Salary:", salary_statistics["median"])

for job in unique_jobs:
    print(job["title"], ":", job["salary_status"])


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

final_report = generate_market_report(llm, market_data)

saved_files = save_market_report(final_report)

print("\nSaved Report Files:")
print(saved_files)

print("\nFinal Market Report:")
print(final_report.model_dump())


print("Enough Jobs Found:", check_enough_jobs(unique_jobs))
print("Total Search Retries:", retry_count)

print("\nJobs Retrieved:", len(all_jobs))
print("Unique Jobs:", len(unique_jobs))

# Display unique jobs
for job in unique_jobs:
    print("Job Title:", job["title"])
    print("Company:", job["company"])
    print("Location:", job["location"])
    print("--------------------")