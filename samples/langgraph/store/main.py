from langgraph.graph import START, StateGraph, MessagesState
from langgraph.runtime import Runtime
from langgraph.store.memory import InMemoryStore
from langgraph.checkpoint.memory import InMemorySaver

store = InMemoryStore()
store.put(("glossary",), "sla", {"meaning": "Service level agreement"})

def lookup(state: MessagesState, runtime: Runtime):
    key = state["messages"][-1].text.strip().lower()
    item = runtime.store.get(("glossary",), key)
    text = item.value["meaning"] if item else "No approved definition."
    return {"messages": [("assistant", text)]}

builder = StateGraph(MessagesState)
builder.add_node("lookup", lookup)
builder.add_edge(START, "lookup")
app = builder.compile(store=store, checkpointer=InMemorySaver())
