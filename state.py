
from typing import TypedDict

# Step 1: Define the structure of our State
class HiringState(TypedDict):
    job_role: str
    location: str
    experience: str
    is_clear: bool


# Step 2: Create a hiring request
# hiring_request: HiringState = {
#     "job_role": "Data Analyst",
#     "location": "Bangalore",
#     "experience": "2 years",
#     "is_clear": False
# }


# Step 3: Print the State
# print(hiring_request)
