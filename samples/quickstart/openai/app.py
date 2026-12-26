import os
import arvadio
from langchain.chat_models import init_chat_model

model = init_chat_model("openai:" + os.environ["OPENAI_MODEL"])
arvadio.serve(model, stream=True, title="Release notes")
