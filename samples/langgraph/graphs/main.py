from langgraph.graph import START, MessagesState, StateGraph
from langgraph.checkpoint.memory import InMemorySaver

def collect(state):
    notes = [m.text for m in state["messages"] if m.type == "human"]
    summary = "## Shift handover\n\n" + "\n".join(f"- {n}" for n in notes)
    return {"messages": [("assistant", summary)]}

builder = StateGraph(MessagesState)
builder.add_node("collect", collect)
builder.add_edge(START, "collect")
app = builder.compile(checkpointer=InMemorySaver())
