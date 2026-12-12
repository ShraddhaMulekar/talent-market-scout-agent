from state import HiringState
from langgraph.graph import StateGraph, START, END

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
    print("Your hiring request is incomplete.")
    print("Please provide the missing job role or location.")

    return {}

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

graph = builder.compile()

result = graph.invoke({
    "job_role": "Data Analyst",
    "location": "Bangalore",
    "experience": "2 years"
})

print("Final State:", result)

print("Decision:", decide_next_step({
    "job_role": "Data Analyst",
    "location": "Bangalore",
    "experience": "2 years",
    "is_clear": True
}))