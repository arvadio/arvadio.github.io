from langgraph.graph import START, MessagesState, StateGraph
from langgraph.checkpoint.memory import InMemorySaver

def draft(state):
    topic = state["messages"][-1].text
    return {"messages": [("assistant", f"Subject: {topic}\n\nPlease review the attached plan.")]}

builder = StateGraph(MessagesState)
builder.add_node("draft", draft)
builder.add_edge(START, "draft")
app = builder.compile(checkpointer=InMemorySaver())
