import sqlite3
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph import START, MessagesState, StateGraph
from langgraph.types import interrupt

conn = sqlite3.connect("support.sqlite", check_same_thread=False)

def review(state):
    request = state["messages"][-1].content
    answer = interrupt({"question": f"Approve {request}?",
                        "choices": ["Approve", "Reject"]})
    return {"messages": [("assistant", "Approved" if answer == "Approve" else "Declined")]}

graph = (StateGraph(MessagesState).add_node("review", review)
         .add_edge(START, "review").compile(checkpointer=SqliteSaver(conn)))
