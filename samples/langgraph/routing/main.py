from langgraph.graph import START, MessagesState, StateGraph

class Listing(MessagesState):
    length_ok: bool
    delivery_ok: bool

def report(state):
    issues = []
    if not state["length_ok"]:
        issues.append("Shorten the description to 160 characters.")
    if not state["delivery_ok"]:
        issues.append("Add shipping details.")
    return {"messages": [("assistant", " ".join(issues) or "Ready for review.")]}

graph = StateGraph(Listing)
graph.add_node("length", lambda s: {"length_ok": len(s["messages"][-1].text) <= 160})
graph.add_node("delivery", lambda s: {"delivery_ok": "shipping" in s["messages"][-1].text.lower()})
graph.add_node("report", report)
graph.add_edge(START, "length")
graph.add_edge(START, "delivery")
graph.add_edge(["length", "delivery"], "report")
app = graph.compile()
