from main import llm
import arvadio
from langgraph.graph import START, MessagesState, StateGraph

model = arvadio.ui(llm)

def respond(state):
    return {"messages": [model.invoke(state["messages"])]}

graph = StateGraph(MessagesState)
graph.add_node("reply", respond)
graph.add_edge(START, "reply")
app = graph.compile()
arvadio.serve(app, generative_ui="components")
