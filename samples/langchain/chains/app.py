import arvadio
from main import release_notes

arvadio.serve(
    release_notes,
    input_mapper=lambda text: {"audience": "store owners", "changes": text},
    title="Release notes",
)
