# Installation

Source: https://arvadio.github.io/installation/

Use Python 3.11–3.14. The wheel includes the React client. Node.js is required only when developing the frontend.

## Install the published version

**0.8.0 opens temporary links by default.** Use `--no-share` for private development. The 0.9 Alpha features described in [the migration guide](https://arvadio.github.io/versions/) require a source checkout until release.

### pip and venv

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install arvadio==0.8.0
arvadio --version
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`. Expect `arvadio 0.8.0`.

### uv

```bash
uv init --bare
uv add arvadio==0.8.0
uv run arvadio --version
```

Skip `uv init` in an existing project. The unpinned commands `pip install arvadio` and `uv add arvadio` select the latest compatible release.

## Choose optional dependencies

| Extra | Use it for |
| --- | --- |
| `agents` | LangChain create_agent, middleware and init_chat_model |
| `sqlite` | LangGraph SQLite and async SQLite savers |
| `agents,sqlite` | Agents with durable personal history |

```bash
uv add "arvadio[agents,sqlite]==0.8.0"
```

With pip use `python -m pip install 'arvadio[agents,sqlite]==0.8.0'`. Install your [model provider](https://arvadio.github.io/providers/) separately. For deployment, pin a reviewed Git commit instead of main and check in your lockfile.

## Verify your environment

**app.py**

```python
import arvadio

def check(prompt):
    return f"Arvadio {arvadio.__version__} received your message."

arvadio.serve(check, title="Connection check")
```

Run `arvadio run app.py --no-share` or `uv run arvadio run app.py --no-share`. Send a message. The returned version should match the CLI. If it differs, use `python -m arvadio.cli --version` in the same environment.

[Build your first project](https://arvadio.github.io/quickstart/) · [Installation errors](https://arvadio.github.io/errors/#startup)
