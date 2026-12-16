from os import environ
from langchain.chat_models import init_chat_model

model = init_chat_model(environ["CHAT_MODEL"])

from langchain_core.messages import HumanMessage, SystemMessage

def draft(notes):
    return [
        SystemMessage(content="Draft a short support reply. Never invent a date or promise a refund."),
        HumanMessage(content=notes),
    ]
