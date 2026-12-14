from uuid import uuid4
from fastapi import FastAPI
from pydantic import BaseModel
from backend.agent.hiring_graph import start_hiring_request, resume_hiring_request
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Talent Market Scout Agent",
    description="AI-powered talent market research API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "https://talent-market-scout-agent-kow05rmrv-shraddha-mulekars-projects.vercel.app"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "message": "Talent Market Scout Agent API is running!"
    }


class HiringRequest(BaseModel):
    job_role: str
    location: str
    experience: str = ""


class ClarificationRequest(BaseModel):
    answer: str
    thread_id: str


@app.post("/hiring-request")
def create_hiring_request(request: HiringRequest):
    thread_id = str(uuid4())

    result = start_hiring_request(
        job_role=request.job_role,
        location=request.location,
        experience=request.experience,
        thread_id=thread_id
    )

    return {
        "thread_id": thread_id,
        "result": result
    }




@app.post("/clarify")
def clarify_hiring_request(request: ClarificationRequest):
    result = resume_hiring_request(
        answer=request.answer,
        thread_id=request.thread_id
    )

    return {
        "thread_id": request.thread_id,
        "result": result
    }



