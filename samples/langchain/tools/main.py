from langchain_core.tools import tool
from langgraph.config import get_stream_writer
from langgraph.graph import START, MessagesState, StateGraph

@tool
def transit(service: str) -> str:
    """Look up business days for a shipping service."""
    terms = {"standard": "3–5 business days", "express": "1–2 business days"}
    return terms.get(service.strip().lower(), "Choose standard or express.")

def estimate(state):
    get_stream_writer()({"type": "status", "message": "Checking shipping terms"})
    result = transit.invoke({"service": state["messages"][-1].text})
    return {"messages": [("assistant", result)]}

builder = StateGraph(MessagesState)
builder.add_node("estimate", estimate)
builder.add_edge(START, "estimate")
app = builder.compile()
