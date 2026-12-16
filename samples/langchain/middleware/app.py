import arvadio
from main import agent

arvadio.serve(agent, title="Case summaries", stream=False)
