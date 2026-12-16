import arvadio
from main import app

arvadio.serve(app, title="Dispatch", agent_names={
    "billing": "Billing review", "logistics": "Order review"
})
