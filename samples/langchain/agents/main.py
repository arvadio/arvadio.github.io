from os import environ
from langchain.chat_models import init_chat_model

model = init_chat_model(environ["CHAT_MODEL"])

from langchain.agents import create_agent
from langchain_core.tools import tool
from langgraph.checkpoint.memory import InMemorySaver

orders = {"A104": "Packed, awaiting pickup", "B225": "Delivered"}

@tool
def order_status(order_id: str) -> str:
    """Look up the current shipping status for one order ID."""
    return orders.get(order_id.strip().upper(), "No order found")

agent = create_agent(
    model,
    tools=[order_status],
    system_prompt="Use order_status for every shipping question. Ask for an ID if missing.",
    checkpointer=InMemorySaver(),
)
