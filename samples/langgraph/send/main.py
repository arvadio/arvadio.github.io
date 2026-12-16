import operator
from typing import Annotated
from langgraph.graph import START, StateGraph, MessagesState
from langgraph.types import Send

class Batch(MessagesState):
    results: Annotated[list[str], operator.add]

def dispatch(state):
    items = state["messages"][-1].text.split(",")[:20]
    return [Send("lookup", {"sku": x.strip().upper()}) for x in items]

def lookup(item):
    sku = item["sku"]
    stock = {"A10": 3, "B20": 0}
    return {"results": [f"{sku}: {stock.get(sku, 'unknown')}"]}

def report(state):
    return {"messages": [("assistant", "\n\n".join(sorted(state["results"])))]}

graph = StateGraph(Batch)
graph.add_conditional_edges(START, dispatch)
graph.add_node("lookup", lookup)
graph.add_node("report", report)
graph.add_edge("lookup", "report")
app = graph.compile()
