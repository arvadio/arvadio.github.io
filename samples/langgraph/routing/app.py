import arvadio
from main import app

arvadio.serve(app, title="Listing review", agent_names={
    "length": "Description length", "delivery": "Shipping details"
})
