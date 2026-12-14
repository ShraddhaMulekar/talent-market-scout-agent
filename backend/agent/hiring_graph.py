from backend.agent.state import HiringState
from langgraph.graph import StateGraph, START, END
from langgraph.types import interrupt, Command
from langgraph.checkpoint.memory import MemorySaver

import backend.agent.state as state

def receive_hiring_request(state: HiringState):
    print("Received hiring request...")

    print(f"Job Role: {state['job_role']}")
    print(f"Location: {state['location']}")
    print(f"Experience: {state.get('experience', 'Not specified')}")

    return {
        "experience": state.get("experience", "")
    }


def check_request_clarity(state: HiringState):
    job_role = (state.get("job_role") or "").strip()
    location = (state.get("location") or "").strip()

    if job_role and location:
        return {"is_clear": True}

    return {"is_clear": False}

def decide_next_step(state: HiringState):
    if state["is_clear"]:
        return "continue"

    return "ask_questions"

def ask_clarification(state: HiringState):

    job_role = (state.get("job_role") or "").strip()
    location = (state.get("location") or "").strip()

    if not job_role and not location:

        answer = interrupt(
            "Please provide job role and location, separated by a comma."
        )

        while "," not in answer:
            answer = interrupt(
                "Invalid format. Please enter both values separated by a comma."
            )

        job_role, location = answer.split(",", 1)

        return {
            "job_role": job_role.strip(),
            "location": location.strip()
        }

    elif not job_role:

        answer = interrupt("Please provide the job role.")

        return {
            "job_role": answer.strip()
        }

    else:

        answer = interrupt("Please provide the location.")

        return {
            "location": answer.strip()
        }

    
builder = StateGraph(HiringState)
builder.add_node("receive_request", receive_hiring_request)
builder.add_node("check_clarity", check_request_clarity)
builder.add_node("ask_clarification", ask_clarification)
builder.add_edge(START, "receive_request")
builder.add_edge("receive_request", "check_clarity")

builder.add_conditional_edges(
    "check_clarity",
    decide_next_step,
    {
        "continue": END,
        "ask_questions": "ask_clarification"
    }
)

builder.add_edge("ask_clarification", "check_clarity")

memory = MemorySaver()

graph = builder.compile(checkpointer=memory)

def start_hiring_request(job_role, location, experience, thread_id):
    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    result = graph.invoke(
        {
            "job_role": job_role,
            "location": location,
            "experience": experience
        },
        config=config
    )

    return result


def resume_hiring_request(answer, thread_id):
    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    result = graph.invoke(
        Command(resume=answer),
        config=config
    )

    return result