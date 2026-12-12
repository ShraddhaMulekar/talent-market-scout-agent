from state import HiringState
from langgraph.graph import StateGraph, START, END

def receive_hiring_request(state: HiringState):
    print("Received hiring request...")

    print(f"Job Role: {state['job_role']}")
    print(f"Location: {state['location']}")
    print(f"Experience: {state['experience']}")

    return {}

builder = StateGraph(HiringState)
builder.add_node("receive_request", receive_hiring_request)
builder.add_edge(START, "receive_request")
builder.add_edge("receive_request", END)

graph = builder.compile()

result = graph.invoke({
    "job_role": "Data Analyst",
    "location": "Bangalore",
    "experience": "2 years"
})

print("Final State:", result)