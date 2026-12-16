from os import environ
from langchain.chat_models import init_chat_model

model = init_chat_model(environ["CHAT_MODEL"])

from typing import Literal
from pydantic import BaseModel, Field

class Ticket(BaseModel):
    queue: Literal["Billing", "Delivery", "Support"]
    priority: int = Field(ge=1, le=3, description="1 is urgent, 3 is routine")
    summary: str

triage = model.with_structured_output(Ticket)

def present(ticket: Ticket) -> str:
    return f"**{ticket.queue}** · P{ticket.priority}\n\n{ticket.summary}"
