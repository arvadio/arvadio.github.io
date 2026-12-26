# Recipes for existing projects

Source: https://arvadio.github.io/examples/recipes/

Turn a Python lookup into a small service directory with typed input and formatted output.

Turn a Python lookup into a small service directory with typed input and formatted output.

## Try it locally

Use [Python 3.11–3.14 with Arvadio installed](https://arvadio.github.io/installation/). This example runs locally without a provider account.

**app.py**

```python
import arvadio

def lookup(service):
    return {"owner": {"search": "Catalog", "auth": "Identity"}.get(service)}

def present(record):
    return record["owner"] or "Check the service name."

arvadio.serve(lookup, input_mapper=lambda s: s.strip().lower(),
              output_mapper=present, suggestions=["Search", "Auth"])
```

```bash
arvadio run app.py --no-share
```

## Check the result

Send ** SEARCH **, **Auth** and **Billing**. Expect Catalog, Identity and the unknown-service hint.

## How it works

The input mapper normalizes the message before lookup. The output mapper formats a complete result. To stream progressive text instead, yield strings directly from a generator.

## If it fails

If the browser displays the Python object, check the output mapper and make sure it returns a string. Keep tool results with private data out of the final message.

## Next steps

[Build a support workflow](https://arvadio.github.io/support-desk/) · [Read an uploaded document](https://arvadio.github.io/uploads/) · [Connect a graph](https://arvadio.github.io/quickstart/langgraph/)
