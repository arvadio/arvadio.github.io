import arvadio
from main import agent

arvadio.serve(
    agent,
    title="Order support",
    description="Look up a shipment or ask a follow-up.",
    suggestions=["Where is order A104?", "Check order B225"],
    stream_nodes=["model"],
)
