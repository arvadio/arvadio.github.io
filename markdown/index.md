# Arvadio - Build beyond the prototype.

Source: https://arvadio.github.io/

Build chat apps in Python with Arvadio, LangChain and LangGraph. Try order tracking, human approval and interactive finance examples with a bundled React UI.

Two-hour load test
  26,058 conversations
  130,290 requests
  0 recorded failures
  590 ms request p95


32 simulated users on one host with synthetic replies. Complete streaming responses took 1.5 seconds at p95. [See the setup, earlier failures and recovery results](https://arvadio.github.io/operations/#postgresql-load-and-recovery-exercise).

## Install Arvadio




```bash
pip install arvadio
```




```bash
uv add arvadio
```




[Five-minute offline quickstart](https://arvadio.github.io/quickstart/) · [Installation options](https://arvadio.github.io/installation/) · [Upgrade guide](https://arvadio.github.io/versions/)

The [arvadio package on PyPI](https://pypi.org/project/arvadio/) includes the React interface and FastAPI server. Version 0.10.1 starts privately. On 0.8.0, use `--no-share` to disable automatic sharing.

## See what you can build

These screenshots come from local Arvadio apps running on sample data. Pick a workflow to see its Python code.




### Dispatch · Answer from a record

[Run Dispatch](https://arvadio.github.io/examples/#dispatch--order-tracking) and ask “Where is B225?” The graph finds the order ID and returns the carrier update. Try Z999 to see how it handles an unknown shipment.

[![Dispatch returning three different shipment statuses in one chat](https://arvadio.github.io/dispatch-chat.png)](https://arvadio.github.io/dispatch-chat.png)




### Order review · Wait for a person

[Build the refund workflow](https://arvadio.github.io/support-desk/) and submit a duplicate shipping charge for review. Restart while the decision is pending, reopen the thread and choose Reject. The local example records the decision without moving money.

[![A support reviewer choosing whether to approve a twelve dollar shipping refund](https://arvadio.github.io/review-chat.png)](https://arvadio.github.io/review-chat.png)




### Meridian · Explore the numbers

[Run Meridian locally](https://arvadio.github.io/meridian/) to chart a year of sales, filter the table and compare loan terms. The sample works offline after installation.

[![Meridian showing a monthly chart and three key figures](https://arvadio.github.io/meridian.png)](https://arvadio.github.io/meridian.png)




## Choose your next step

[Try an interactive calculator](https://arvadio.github.io/interactive/)

[Existing Python project](https://arvadio.github.io/reference/) · [Production and login](https://arvadio.github.io/production/) · [Client delivery](https://arvadio.github.io/clients/) · [Status and migration](https://arvadio.github.io/versions/)

## Learn with one small project


- [First LangChain app](https://arvadio.github.io/first-chain/): Connect a prompt, a practice model and a parser. Translate a greeting without an API key.
- [First LangGraph app](https://arvadio.github.io/first-graph/): Trace a message through one node. Learn what state, edges and compile mean.
- [Ask a PDF](https://arvadio.github.io/langchain/uploads/): Drop a policy into chat. Split, embed and cite its pages in your own Python code.
- [Share a demo](https://arvadio.github.io/cli/): Open on your phone or send a temporary Cloudflare link to a teammate.



## Already have a graph?

If `main.py` exports a compiled graph called `app`, add this file beside it.

**app.py**

```python
import arvadio
from main import app

arvadio.serve(app, title="Support desk")
```

[Install Arvadio](https://arvadio.github.io/installation/), then run `uv run arvadio run app.py --no-share`. The Python package includes the browser client.

## Find your integration


- [LangChain](https://arvadio.github.io/langchain/agents/): Connect models, agents, prompts, tools, retrieval pipelines and output parsers.
- [LangGraph](https://arvadio.github.io/langgraph/graphs/): Render state updates, branches, nested workflows and approval requests.
- [History and persistence](https://arvadio.github.io/chat-history/): Resume saved threads from an existing checkpointer.
- [Deployment](https://arvadio.github.io/deployment/): Choose a process model, configure the reverse proxy and test recovery.


## Resolve a problem

Look up a [run error](https://arvadio.github.io/errors/), check the [integration matrix](https://arvadio.github.io/compatibility/) or review the [Python API](https://arvadio.github.io/reference/).

## Which framework fits your project?

Choose based on what you want to build and which parts of the interface you want to own. These tools can work together. Arvadio itself uses FastAPI and React.

| Framework | A good starting point for | How you build |
| --- | --- | --- |
| **Arvadio** | A chat interface for an existing LangChain or LangGraph project | Pass a runnable or graph to `serve`. The bundled client handles streaming, threads, tool activity and approval prompts. |
| [Streamlit](https://docs.streamlit.io/) | A dashboard with chat beside charts and filters | Write Python widgets and manage reruns, session state and chat history. |
| [FastAPI](https://fastapi.tiangolo.com/) | A custom backend for multiple web or mobile clients | Define endpoints and response models. Pair them with a frontend of your choice. |
| [Gradio](https://www.gradio.app/docs) | A shareable model demo with inputs such as images and audio | Wrap a prediction function in an interface or arrange components with Blocks. |
| [Chainlit](https://docs.chainlit.io/) | A conversational app with custom steps and actions | Define message handlers and lifecycle hooks in Python. |
| [CopilotKit](https://docs.copilotkit.ai/) | Add an in-app assistant to an existing product | Connect agent state and user actions to React components. Arvadio bundles a standalone client for Python apps. |
| [Panel](https://panel.holoviz.org/) | An interactive data exploration workspace | Combine reactive Python views, plots and chat components. |
| [Dash](https://dash.plotly.com/) | An analytics application with linked charts | Define layouts and callbacks connecting controls to visualizations. |
| [React](https://react.dev/) | A bespoke product interface | Build your components, interactions and connection to an API in JavaScript or TypeScript. |

## Use Arvadio with an AI coding assistant

**[Download the offline Arvadio guide](https://arvadio.github.io/arvadio-assistant.md)** and attach it to the chat if your assistant cannot browse GitHub or this website. The file includes installation, Python signatures, graph examples, history and troubleshooting. With 0.10.1 or later you can also run `arvadio docs --export arvadio.md` without network access.

Give your assistant the [documentation index](https://arvadio.github.io/llms.txt) to find relevant guides or the [complete Markdown documentation](https://arvadio.github.io/llms-full.txt) for offline use. For a project installed from PyPI, use this prompt.

```text
Use Arvadio from https://pypi.org/project/arvadio/.
Read https://arvadio.github.io/llms.txt and check my installed version.
For 0.10.1, use https://arvadio.github.io/releases/0.10.1/signatures.md.
Connect my existing Python workflow in app.py and show how to run it locally.
```
