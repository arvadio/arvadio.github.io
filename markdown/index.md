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




If your `main.py` exports a compiled LangGraph workflow as `app`, save this as `app.py` beside it. Keep terminal input loops under a main guard.

**app.py**

```python
import arvadio
from main import app

arvadio.serve(app)
```

```bash
arvadio run app.py --no-share
```

[Connect an existing agent](https://arvadio.github.io/quickstart/existing/) · [Start with ChatOpenAI](https://arvadio.github.io/quickstart/openai/) · [Build a graph](https://arvadio.github.io/quickstart/langgraph/)

[Five-minute offline quickstart](https://arvadio.github.io/quickstart/) · [Installation options](https://arvadio.github.io/installation/) · [Upgrade guide](https://arvadio.github.io/versions/)

The [arvadio package on PyPI](https://pypi.org/project/arvadio/) includes the React interface and FastAPI server. Version 0.11.1 starts privately. On 0.8.0, use `--no-share` to disable automatic sharing.

## Follow a tool call

![Warehouse answer alongside Developer trace, showing the stock node, inventory tool and streamed model output](https://arvadio.github.io/warehouse-trace.png)

[Warehouse example](https://github.com/arvadio/arvadio/blob/main/examples/warehouse.py) · Captured before release with the 0.11.1 feature set · LangGraph with an offline LangChain model fixture.

From the source checkout, run `arvadio run examples/warehouse.py --debug --no-share`. Ask **How many T12 units are available?** and open **Developer trace**. Look for one inventory call and one model call. The example streams a fixed response based on a real local lookup. Its timing does not predict hosted performance.

## Explore the playground


- [Streaming](https://arvadio.github.io/streaming/): Choose the graph node your users hear from.
- [Threads](https://arvadio.github.io/threads/): Reopen a chat and check what the agent remembers.
- [Generative UI](https://arvadio.github.io/interactive/): Turn a model tool call into an interactive view.
- [Tools and approvals](https://arvadio.github.io/workflows/): Pause before a tool changes a record.
- [Debugging](https://arvadio.github.io/debugging/): Trace a failed turn from browser to model.
- [Customization](https://arvadio.github.io/customize/): Change the welcome screen, colors and prompts.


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

**[Download the offline Arvadio guide](https://arvadio.github.io/arvadio-assistant.md)** and attach it to the chat if your assistant cannot browse GitHub or this website. The file includes installation, Python signatures, graph examples, history and troubleshooting. With 0.11.1 or later you can also run `arvadio docs --export arvadio.md` without network access.

Give your assistant the [documentation index](https://arvadio.github.io/llms.txt) to find relevant guides or the [complete Markdown documentation](https://arvadio.github.io/llms-full.txt) for offline use. For a project installed from PyPI, use this prompt.

```text
Use Arvadio from https://pypi.org/project/arvadio/.
Read https://arvadio.github.io/llms.txt and check my installed version.
For 0.11.1, use https://arvadio.github.io/releases/0.11.1/signatures.md.
Connect my existing Python workflow in app.py and show how to run it locally.
```

## Project resources

[Benchmarks and limitations](https://arvadio.github.io/benchmarks/) · [Versions](https://arvadio.github.io/versions/) · [Support](https://github.com/arvadio/arvadio/blob/main/SUPPORT.md) · [Contributing](https://github.com/arvadio/arvadio/blob/main/CONTRIBUTING.md) · [Security](https://github.com/arvadio/arvadio/security/policy) · [Apache 2.0](https://github.com/arvadio/arvadio/blob/main/LICENSE)
