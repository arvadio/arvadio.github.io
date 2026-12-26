from main import llm
import arvadio

arvadio.serve(llm, generative_ui="components", storage="drafts.sqlite")
