from langchain_core.messages import AIMessage
from langgraph.graph import START, END, MessagesState, StateGraph

def greet(state: MessagesState):
    name = state["messages"][-1].content
    return {"messages": [AIMessage(content=f"Hello, {name}!")]}

builder = StateGraph(MessagesState)
builder.add_node("greet", greet)
builder.add_edge(START, "greet")
builder.add_edge("greet", END)
graph = builder.compile()

if __name__ == "__main__":
    result = graph.invoke({"messages": [("user", "Asha")]})
    print(result["messages"][-1].content)
