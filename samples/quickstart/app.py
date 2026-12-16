import arvadio
from main import workflow

arvadio.serve(
    workflow,
    title="Release desk",
    description="Prepare the checks for an upcoming change.",
    suggestions=["Schema migration", "Update the homepage"],
)
