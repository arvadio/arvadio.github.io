import arvadio
from main import build, to_state, history

arvadio.serve(
    agent=build(),
    input_mapper=to_state,
    history_mapper=history,
    stream=False,
    title="Ticket routing",
)
