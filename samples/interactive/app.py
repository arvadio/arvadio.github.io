import os
import arvadio
from langchain.chat_models import init_chat_model

model = init_chat_model(os.environ["CHAT_MODEL"])
arvadio.serve(model, title="Planning desk", theme="dark", generative_ui="components")
