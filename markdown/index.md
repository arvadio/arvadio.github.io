# Arvadio — AI Agent Development Toolkit

Source: https://arvadio.github.io/

Arvadio is an open-source Python toolkit for developing, visualizing, testing and debugging AI agents, with generative UI, interactive components and developer tools.

## Install Arvadio




```bash
pip install arvadio
```




```bash
uv add arvadio
```




[Five-minute offline quickstart](https://arvadio.github.io/quickstart/) · [Installation options](https://arvadio.github.io/installation/) · [Upgrade guide](https://arvadio.github.io/versions/)

The [arvadio package on PyPI](https://pypi.org/project/arvadio/) includes the React interface and FastAPI server. Version 0.11.0 starts privately. On 0.8.0, use `--no-share` to disable automatic sharing.

## Connect your agent

If `main.py` already exports a compiled LangGraph workflow named `app`, save this beside it.

**playground.py**

```python
import arvadio
from main import app

arvadio.serve(app)
```

```bash
arvadio run playground.py --no-share
```

Send a question, open Activity and compare the visible steps with your graph. Start a new chat to test [thread isolation](https://arvadio.github.io/chat-history/). If the response stalls, use the [streaming guide](https://arvadio.github.io/streaming/) and [error codes](https://arvadio.github.io/errors/).

## See what you can build

Explore the chat interface before and after the first message. [Download all three Python apps](https://arvadio.github.io/conversations.zip) and extract the ZIP. Each runs offline after installation with fixed sample data and no API key.




[The empty Pulse chat with a conversation sidebar, message box, attachment control and a suggested question.](https://arvadio.github.io/new-chat.png)




### Did search recover?

An engineer sees complaints about slow searches. In Pulse, choose the suggested question to plot p95 latency. Then ask **“Write a short update for my team.”** The response summarizes the recovery without guessing the cause.

[Pulse charts a search latency spike and recovery from 1,240 to 186 milliseconds.](https://arvadio.github.io/pulse.png) · [Watch the conversation](https://arvadio.github.io/pulse.gif)

```bash
arvadio run pulse.py
```

[Read the model code](https://github.com/arvadio/arvadio/blob/main/examples/conversations/pulse.py) · [How interactive responses work](https://arvadio.github.io/interactive/)




### When can both teams meet?

Maya is in Bengaluru and her interviewers are in London. Choose Wednesday at 11:30 am and submit the decision. The graph resumes with a draft that includes both local times. Nothing is sent.

[Studio recruiting pauses for a choice of interview slots across two time zones.](https://arvadio.github.io/studio.png) · [Watch the conversation](https://arvadio.github.io/studio.gif)

```bash
arvadio run studio.py
```

[Read the scheduling graph](https://github.com/arvadio/arvadio/blob/main/examples/conversations/studio.py) · [How to pause and resume a workflow](https://arvadio.github.io/workflows/)




### Can I make the 2 pm train?

Start with the four-hour Kyoto stopover. Then ask **“What if it rains?”** The planner swaps the garden for an indoor stop while keeping the 1:15 pm luggage pickup. A single Python function returns both plans as Markdown.

[A Kyoto morning itinerary with time for lunch and a 45-minute train connection.](https://arvadio.github.io/kyoto.png) · [Watch the conversation](https://arvadio.github.io/kyoto.gif)

```bash
arvadio run kyoto.py
```

[Read the planning function](https://github.com/arvadio/arvadio/blob/main/examples/conversations/kyoto.py) · [Start with plain Python](https://arvadio.github.io/quickstart/)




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

[How streaming and threads work](https://arvadio.github.io/runtime/) · [API implementation guide](https://arvadio.github.io/api-internals/) · [Component reference](https://arvadio.github.io/components/) · [Debug your graph](https://arvadio.github.io/diagnostics/)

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

**[Download the offline Arvadio guide](https://arvadio.github.io/arvadio-assistant.md)** and attach it to the chat if your assistant cannot browse GitHub or this website. The file includes installation, Python signatures, graph examples, history and troubleshooting. With 0.11.0 or later you can also run `arvadio docs --export arvadio.md` without network access.

Give your assistant the [documentation index](https://arvadio.github.io/llms.txt) to find relevant guides or the [complete Markdown documentation](https://arvadio.github.io/llms-full.txt) for offline use. For a project installed from PyPI, use this prompt.

```text
Use Arvadio from https://pypi.org/project/arvadio/.
Read https://arvadio.github.io/llms.txt and check my installed version.
For 0.11.0, use https://arvadio.github.io/releases/0.11.0/signatures.md.
Connect my existing Python workflow in app.py and show how to run it locally.
```

## Measured limits


  Two-hour load test
  26,058 conversations
  130,290 requests
  0 recorded failures
  590 ms request p95


32 simulated users on one host with synthetic replies. Complete streaming responses took 1.5 seconds at p95. [See the setup, earlier failures and recovery results](https://arvadio.github.io/operations/#postgresql-load-and-recovery-exercise).

[Compare concurrency, failures and inference results](https://arvadio.github.io/benchmarks/).
