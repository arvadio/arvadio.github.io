# Connect a model

Source: https://arvadio.github.io/generative-ui/models/

Offer a model display tools while keeping ordinary questions conversational.

Offer a model display tools while keeping ordinary questions conversational.

## Try it locally

If you have a tool-capable model called `llm` in `main.py`, keep it. Otherwise install `arvadio`, `langchain` and your [provider package](https://arvadio.github.io/providers/). Configure its credentials and set `CHAT_MODEL` to the provider and model ID, for example `openai:gpt-4.1-mini`. Model requests can incur charges.

**main.py**

```python
import os
from langchain.chat_models import init_chat_model

llm = init_chat_model(os.environ["CHAT_MODEL"])
```

Save the launcher alongside it.

**app.py**

```python
from main import llm
import arvadio

arvadio.serve(llm, generative_ui="components")
```

```bash
arvadio run app.py --no-share
```

## Check the result

Ask **What is a return policy?** Then ask **Make a table with SKU A at 12 units and B at 6 units.** Check both values and try filtering for B. A provider may choose text instead.

## How it works

Off is the default. Components mode offers structured views on eligible requests. Full mode can also offer sandboxed applications. Tool selection depends on model support, request and client capabilities. A separately configured `ui_model` can add another request and cost.

## If it fails

If the model prints source code, verify that the active model accepts tool definitions. Check whether the call was emitted, validated and displayed before changing instructions.

## Next steps

[Bind in a graph](https://arvadio.github.io/generative-ui/langgraph/) · [Model evidence](https://arvadio.github.io/generative-ui/compatibility/)
