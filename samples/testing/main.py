from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langgraph.graph import START, MessagesState, StateGraph

def build():
    model = FakeListChatModel(responses=["Ready."])
    graph = StateGraph(MessagesState)
    graph.add_node("answer", lambda state: {
        "messages": [model.invoke(state["messages"])]
    })
    graph.add_edge(START, "answer")
    return graph.compile()

