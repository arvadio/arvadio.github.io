from langgraph.graph import StateGraph, START, MessagesState
from langgraph.checkpoint.memory import InMemorySaver

def review(state):
    draft = state["messages"][-1].text.lower()
    result = "Verify this promise." if "guaranteed" in draft else "No guarantee detected."
    return {"messages": [("assistant", result)]}

child = StateGraph(MessagesState)
child.add_node("review", review)
child.add_edge(START, "review")

parent = StateGraph(MessagesState)
parent.add_node("policy", child.compile())
parent.add_edge(START, "policy")
app = parent.compile(checkpointer=InMemorySaver())
