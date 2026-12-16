import arvadio
from main import app

arvadio.serve(app, title="Draft review", agent_names={"policy": "Policy check"})
