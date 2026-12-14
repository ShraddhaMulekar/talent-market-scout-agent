import os
import requests
from dotenv import load_dotenv
from langchain_core.tools import tool
load_dotenv()
@tool

def search_jobs(job_role: str, location: str):
    """
    Search real job postings from Adzuna.

    Args:
        job_role: The job title to search for.
        location: The city where jobs should be searched.
    """

    app_id = os.getenv("ADZUNA_APP_ID")
    app_key = os.getenv("ADZUNA_APP_KEY")

    if not app_id or not app_key:
        raise ValueError("Adzuna API credentials are missing.")

    url = "https://api.adzuna.com/v1/api/jobs/in/search/1"

    params = {
        "app_id": app_id,
        "app_key": app_key,
        "what": job_role,
        "where": location,
        "results_per_page": 10
    }

    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()

        data = response.json()

        return data

    except requests.exceptions.RequestException as error:
        return {
            "error": f"Job search failed: {error}",
            "results": [],
            "count": 0
        }