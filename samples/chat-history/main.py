import sqlite3
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph import START, MessagesState, StateGraph

conn = sqlite3.connect("handover.db", check_same_thread=False)

def summarize(state):
    notes = [m.text for m in state["messages"] if m.type == "human"]
    return {"messages": [("assistant", "\n".join(f"- {note}" for note in notes))]}

builder = StateGraph(MessagesState)
builder.add_node("chat", summarize)
builder.add_edge(START, "chat")
app = builder.compile(checkpointer=SqliteSaver(conn))
