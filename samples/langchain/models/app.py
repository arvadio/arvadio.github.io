import arvadio
from main import model, draft

arvadio.serve(
    model,
    input_mapper=draft,
    title="Support drafts",
    placeholder="Paste the case notes",
)
