# What is Arvadio?

Source: https://arvadio.github.io/overview/

Choose a starting point for an existing Python agent, a new LangGraph workflow or an offline chat. Trace the first request from browser to Python.

Arvadio is an AI Agent Development Toolkit. Run an existing Python workflow in a browser, follow its tool calls and inspect how it responds before sharing it.

## Choose your starting point


- [I have an agent](https://arvadio.github.io/quickstart/existing/): Import a callable or compiled graph without rebuilding it.
- [I want a local demo](https://arvadio.github.io/quickstart/): Run a working order lookup with no account or API key.
- [I use LangGraph](https://arvadio.github.io/quickstart/langgraph/): Watch a graph retain state across turns.
- [I use ChatOpenAI](https://arvadio.github.io/quickstart/openai/): Stream a model response with your own credentials.


## Follow one request

Install with `pip install arvadio` or `uv add arvadio`. Save this as `app.py`.

**app.py**

```python
import arvadio

def route(question):
    return "Billing team" if "invoice" in question.lower() else "Support team"

arvadio.serve(route, suggestions=["Where is my invoice?"])
```

```bash
arvadio run app.py --no-share
```

1. Select **Where is my invoice?** in the browser. The client submits the message for the active thread.
2. The Python server invokes your function. Here a string check chooses the answer. No model runs.
3. The client displays **Billing team**. Ask **Can I change my address?** to take the other branch.
4. Replace the function with your own workflow. Your application still owns retrieval, model selection, prompts and business actions.

## What to inspect next

| Question | Where to look |
|---|---|
| Why did the answer arrive all at once? | [Streaming and buffering](https://arvadio.github.io/streaming/) |
| Where are my previous messages? | [Threads](https://arvadio.github.io/threads/) and [storage](https://arvadio.github.io/persistence/) |
| Can the user approve a write? | [Human-in-the-loop](https://arvadio.github.io/workflows/) |
| Why did a chart become text? | [Display diagnostics](https://arvadio.github.io/generative-ui/debugging/) |
| Can I open it on a phone? | [Sharing and privacy](https://arvadio.github.io/sharing/) |

Check [your installed version](https://arvadio.github.io/versions/) before using development-only examples. Keep the local server private while testing with customer data.
