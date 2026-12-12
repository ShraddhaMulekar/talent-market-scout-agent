from state import HiringState
from langgraph.graph import StateGraph, START, END
from langgraph.types import interrupt, Command
from langgraph.checkpoint.memory import MemorySaver

def receive_hiring_request(state: HiringState):
    print("Received hiring request...")

    print(f"Job Role: {state['job_role']}")
    print(f"Location: {state['location']}")
    print(f"Experience: {state['experience']}")

    return {}

def check_request_clarity(state: HiringState):
    job_role = state.get("job_role")
    location = state.get("location")

    if job_role.strip() and location.strip():
        return {"is_clear": True}
    
    return {"is_clear": False}

def decide_next_step(state: HiringState):
    if state["is_clear"]:
        return "continue"

    return "ask_questions"

def ask_clarification(state: HiringState):
    answer = interrupt(
        "Your hiring request is incomplete. Please provide the missing location."
    )

    print("Human's answer:", answer)

    return {
        "location": answer,
        "is_clear": True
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

builder.add_edge("ask_clarification", END)

memory = MemorySaver()

graph = builder.compile(checkpointer=memory)

config = {
    "configurable": {
        "thread_id": "hiring-session-1"
    }
}

result = graph.invoke(
    {
        "job_role": "Data Analyst",
        "location": "",
        "experience": "2 years"
    },
    config=config
)

print("Paused Result:", result)

result = graph.invoke(
    Command(resume="Bangalore"),
    config=config
)

print("Final State:", result)
