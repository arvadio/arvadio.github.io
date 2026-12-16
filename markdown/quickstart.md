# Build your first app

Source: https://arvadio.github.io/quickstart/

Create a small LangChain workflow that prepares a release checklist from a change request. It works without an API key. Follow [installation](https://arvadio.github.io/installation/) first.

## 1. Define your LangChain workflow

A runnable can wrap ordinary business logic. Here a request mentioning a database migration gets an additional backup check.

**main.py**

```python
from langchain_core.runnables import RunnableLambda

def checklist(change):
    items = ["Verify the release owner", "Run regression tests"]
    if "migration" in change.lower():
        items.append("Test rollback with a recent backup")
    return "## Release checklist\n\n" + "\n".join(f"- {item}" for item in items)

workflow = RunnableLambda(checklist)
```

Verify the Python component independently from the browser.

**pip environment**

```bash
python -c "from main import workflow; print(workflow.invoke('Schema migration'))"
```

**uv environment**

```bash
uv run python -c "from main import workflow; print(workflow.invoke('Schema migration'))"
```

## 2. Connect Arvadio

Keep the two files in the same directory.

**app.py**

```python
import arvadio
from main import workflow

arvadio.serve(
    workflow,
    title="Release desk",
    description="Prepare the checks for an upcoming change.",
    suggestions=["Schema migration", "Update the homepage"],
)
```

## 3. Run and compare

**pip environment**

```bash
arvadio run app.py --no-share
```

**uv environment**

```bash
uv run arvadio run app.py --no-share
```

For pip environments, run `arvadio run app.py --no-share`. The default address is http://127.0.0.1:8501. Compare both starters. Only the migration should add a rollback check. Stop with Ctrl+C.

## 4. Replace the workflow

Import your own runnable or compiled graph in app.py. Keep your existing model and database configuration in main.py. A callable receives only the latest prompt. For multi-turn context, choose a [checkpointed graph](https://arvadio.github.io/langgraph/graphs/).

[Try a complete shipment workflow](https://arvadio.github.io/examples/) · [Use an AI model](https://arvadio.github.io/providers/)
