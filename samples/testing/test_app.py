from fastapi.testclient import TestClient
from main import build
import arvadio

def test_reply():
    graph = build()
    result = graph.invoke({"messages": [("user", "hello")]})
    assert result["messages"][-1].text == "Ready."
    with TestClient(arvadio.create_app(graph)) as client:
        assert client.get("/health").text == "ok"
