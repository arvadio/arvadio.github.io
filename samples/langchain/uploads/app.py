import arvadio
from main import chain, retrieve

arvadio.serve(
    chain,
    title="Policy reader",
    file_mapper=retrieve,
    input_mapper=lambda question: {"question": question, "context": "No attachment."},
)
