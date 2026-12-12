import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from jobs_tool import search_jobs
from job_cleaner import clean_job, remove_duplicate_jobs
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
tool_call = response.tool_calls[0]

# Execute the Adzuna search
job_results = search_jobs.invoke(tool_call["args"])

# Display the results
print("Total Jobs Found:", job_results.get("count"))

if job_results.get("error"):
    print("Error:", job_results["error"])
else:
    # Clean all jobs
    cleaned_jobs = [
        clean_job(job)
        for job in job_results.get("results", [])
    ]

# Remove duplicate jobs
unique_jobs = remove_duplicate_jobs(cleaned_jobs)

print("Jobs Retrieved:", len(cleaned_jobs))
print("Unique Jobs:", len(unique_jobs))

# Display unique jobs
for job in unique_jobs:
    print("Job Title:", job["title"])
    print("Company:", job["company"])
    print("Location:", job["location"])
    print("--------------------")