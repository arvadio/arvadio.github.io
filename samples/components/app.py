from os import environ
from langchain.chat_models import init_chat_model
import arvadio

model = init_chat_model(environ["CHAT_MODEL"])
arvadio.serve(model, generative_ui="components", suggestions=[
    "Create a loan calculator for $100,000 at 5% over 15 years",
    "Chart orders for Mon 12, Tue 18, Wed 15",
    "Make a form with a required project name",
])
