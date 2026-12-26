# Custom panels and renderers

Source: https://arvadio.github.io/customization/extensions/

Choose a supported extension point before forking the frontend.

Choose a supported extension point before forking the frontend.

## Try it locally

Use [Python 3.11–3.14 with Arvadio installed](https://arvadio.github.io/installation/). This example runs locally without a provider account.

**app.py**

```python
import arvadio

def lookup(order):
    status = {"A104": "Packed", "B225": "In transit"}
    return status.get(order.strip().upper(), "Order not found.")

arvadio.serve(lookup, title="Orders", description="Try A104", font="mono")
```

```bash
arvadio run app.py --no-share
```

## Check the result

Send A104 and verify the ordinary text response. Decide whether the next requirement concerns data, a message view or the whole shell.

## How it works

For message-specific layouts use the [component catalog](https://arvadio.github.io/components/). For a separate customer dashboard use the [client protocol](https://arvadio.github.io/clients/). The development registry composes supported views. It does not install arbitrary React packages into the bundled browser.

## If it fails

Avoid importing internal client modules as a stable SDK. Keep business actions in an authenticated service.

## Next steps

[Complete styling example](https://arvadio.github.io/customize/) · [Settings](https://arvadio.github.io/configuration/)
