from dataclasses import dataclass
from langgraph.graph import START, StateGraph, MessagesState
from langgraph.runtime import Runtime

@dataclass(frozen=True)
class Policy:
    days: int

def check(state: MessagesState, runtime: Runtime[Policy]):
    value = state["messages"][-1].text.strip()
    if not value.isdecimal() or len(value) > 4:
        result = "Enter the number of days since delivery."
    else:
        result = "Within the return window." if int(value) <= runtime.context.days else "Review required."
    return {"messages": [("assistant", result)]}

graph = StateGraph(MessagesState, context_schema=Policy)
graph.add_node("check", check)
graph.add_edge(START, "check")
app = graph.compile()
