from typing import Literal
from langgraph.graph import START, StateGraph, MessagesState
from langgraph.types import Command

class Case(MessagesState):
    queue: str

def route(state: Case) -> Command[Literal["billing", "logistics"]]:
    text = state["messages"][-1].text.lower()
    if "invoice" in text:
        return Command(update={"queue": "Billing"}, goto="billing")
    return Command(update={"queue": "Order support"}, goto="logistics")

def receipt(state):
    return {"messages": [("assistant", f"Suggested queue: {state['queue']}")]}

graph = StateGraph(Case)
graph.add_node("route", route)
graph.add_node("billing", receipt)
graph.add_node("logistics", receipt)
graph.add_edge(START, "route")
app = graph.compile()
