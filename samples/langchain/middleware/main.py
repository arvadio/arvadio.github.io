from os import environ
from langchain.chat_models import init_chat_model

model = init_chat_model(environ["CHAT_MODEL"])

import re
from langchain.agents import create_agent
from langchain.agents.middleware import before_model
from langchain_core.messages import HumanMessage

@before_model
def hide_reference(state, runtime):
    last = state["messages"][-1]
    if isinstance(last, HumanMessage) and isinstance(last.content, str):
        text = re.sub(r"CUST-[0-9]+", "[customer]", last.content)
        return {"messages": [HumanMessage(id=last.id, content=text)]}
    return None

agent = create_agent(
    model,
    tools=[],
    middleware=[hide_reference],
    system_prompt="Summarize the support case in one sentence.",
)
