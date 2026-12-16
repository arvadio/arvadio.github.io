# Runtime context

Source: https://arvadio.github.io/langgraph/context/

Supply the business policy for one deployment without asking the model or customer to choose a return window.

This example runs locally without a model account.

## 1. Build with LangGraph

Save the workflow in `main.py`. If your project already exposes an equivalent component, keep your implementation and skip to the connection step.

**main.py**

```python
from dataclasses import dataclass
from langgraph.graph import START, StateGraph, MessagesState
from langgraph.runtime import Runtime

@dataclass(frozen=True)
class Policy:
    days: int

def check(state: MessagesState, runtime: Runtime[Policy]):
    value = state["messages"][-1].text.strip()
    if not value.isdecimal() or len(value) > 4:
        result = "Enter the number of days since delivery."
    else:
        result = "Within the return window." if int(value) <= runtime.context.days else "Review required."
    return {"messages": [("assistant", result)]}

graph = StateGraph(MessagesState, context_schema=Policy)
graph.add_node("check", check)
graph.add_edge(START, "check")
app = graph.compile()
```



## 2. Connect Arvadio

Create `app.py` in the same directory. This file owns the browser interface and imports the workflow.

**app.py**

```python
import arvadio
from main import app, Policy

arvadio.serve(app, context=Policy(days=30), title="Return window",
              placeholder="Days since delivery")
```

## 3. Check the result

**pip environment**

```bash
arvadio run app.py --no-share
```

**uv environment**

```bash
uv run arvadio run app.py --no-share
```

Enter `30` and `31` to check both sides of the policy boundary.

## Before deployment

The same context is shared across turns and users. Keep it immutable. Resolve user identity and permissions separately. Verify actual order dates before approving a return.

[Browse project examples](https://arvadio.github.io/examples/) · [Find an error](https://arvadio.github.io/errors/) · [Python reference](https://arvadio.github.io/reference/)
