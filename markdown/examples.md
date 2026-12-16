# Project examples

Source: https://arvadio.github.io/examples/

Run three Python projects with LangGraph and Arvadio. Look up orders, pause for refund approval and explore revenue with a filterable chart.

## Customer support · Review a duplicate charge

[Build the local support desk](https://arvadio.github.io/support-desk/) and enter “a $12 refund for duplicate shipping on order A104”. The graph waits for a decision. Choose **Reject** and submit to see **Declined**. Try the same request again and restart the server before deciding to test checkpoint recovery.

![Order review paused for an approval in the local SQLite example](https://arvadio.github.io/review-chat.png)

## Meridian · Interactive finance workspace

[Download the two-file LangGraph example](https://arvadio.github.io/meridian.zip) and [follow the walkthrough](https://arvadio.github.io/meridian/). Try a revenue chart, a loan payment or an investment projection. All three work with sample data offline.

![Filtering a year of revenue to December](https://arvadio.github.io/meridian.gif)

## Dispatch · Order tracking

A support team needs a reliable answer to “Where is my order?” This workflow looks up an ID in a catalog and returns the recorded status. No model account is required.

Pick an ID below. This browser preview uses fixed sample records. Choose **Z999** to see how a missing order is handled.



The preview above uses local sample records. Here is the same catalog in the running Python app.

![Dispatch answering questions about A104, B225 and C310](https://arvadio.github.io/dispatch-chat.png)

[Download both Python files and setup instructions](https://arvadio.github.io/dispatch.zip)

## 1. Build the LangGraph workflow

After [installation](https://arvadio.github.io/installation/), create a directory containing these two files. The lookup node extracts an ID, checks for a match and returns a single assistant message.

**main.py**

```python
"""Read-only tracking workflow with a small local shipment catalog."""
import re

from langgraph.graph import START, MessagesState, StateGraph

SHIPMENTS = {
    "A104": ("Packed", "Awaiting carrier pickup"),
    "B225": ("In transit", "Arrived at the regional hub"),
    "C310": ("Delivered", "Signed for at reception"),
}


def lookup(state: MessagesState):
    question = state["messages"][-1].text.upper()
    match = re.search(r"\b[A-Z][0-9]{3}\b", question)
    if not match:
        answer = "Enter the four-character order ID, for example A104."
    elif match[0] not in SHIPMENTS:
        answer = "No shipment found. Check the ID on the order receipt."
    else:
        status, note = SHIPMENTS[match[0]]
        answer = f"**{match[0]} · {status}**\n\n{note}."
    return {"messages": [("assistant", answer)]}


builder = StateGraph(MessagesState)
builder.add_node("lookup", lookup)
builder.add_edge(START, "lookup")
app = builder.compile()
```

## 2. Connect Arvadio

Import the compiled graph. Set the page title, starter prompts and composer placeholder here. You can change them without changing the lookup.

**app.py**

```python
import arvadio
from main import app

arvadio.serve(
    app,
    title="Dispatch",
    description="Check a shipment using the order ID on your receipt.",
    placeholder="Where is my order?",
    suggestions=["Track A104", "Find B225", "Check C310"],
)
```

## 3. Run the project

**pip environment**

```bash
arvadio run app.py --no-share
```

**uv environment**

```bash
uv run arvadio run app.py --no-share
```

Ask **Where is B225?** and compare the answer to the preview. Try a missing ID and a message with no ID. The graph handles these cases separately.

## 4. Connect a real order service

Replace SHIPMENTS with a read-only repository method. Obtain customer identity from trusted authentication, restrict every query to that customer and return only fields approved for display. An order number alone cannot establish ownership. Test the missing-order and access-denied cases with the same public response.

## More projects


- [Support agent](https://arvadio.github.io/langchain/agents/): Use a tool-calling model to resolve shipping questions.
- [Policy assistant](https://arvadio.github.io/langchain/rag/): Split, index and retrieve a handbook before answering.
- [Shift handover](https://arvadio.github.io/memory/savers/): Keep a running checklist across server restarts.
- [Editorial review](https://arvadio.github.io/workflows/): Pause a draft and collect a human decision.
- [Incident updates](https://arvadio.github.io/streaming/): Stream only the public response from a writing node.
- [Batch inventory](https://arvadio.github.io/langgraph/send/): Dispatch work dynamically with LangGraph Send.
