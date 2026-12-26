# Generated HTML apps

Source: https://arvadio.github.io/generative-ui/custom-apps/

Try a self-contained interactive preview when a fixed display cannot express the requested behavior.

Try a self-contained interactive preview when a fixed display cannot express the requested behavior.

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

arvadio.serve(llm, generative_ui="full")
```

```bash
arvadio run app.py --no-share
```

## Check the result

Ask **Build an offline seating planner for six seats with a reset button.** Inspect the proposed app before running it. Toggle two seats and verify that reset clears both. Check keyboard operation too.

## How it works

A supported client can offer `create_custom_app`. The model returns source that the client can run inside an isolated frame. Partial code is not executed as it streams. Preview state belongs to that app. A reset changes local state only unless you have built another explicit integration.

## If it fails

Do not type secrets into generated forms. Sandboxing cannot guarantee correct calculations or honest content. If the model returns Markdown, inspect the registered tools and provider finish reason. Avoid executing incomplete source.

## Next steps

[Modes and safety](https://arvadio.github.io/interactive/) · [State and submissions](https://arvadio.github.io/generative-ui/state-events/)
