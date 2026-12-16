import arvadio
from main import retriever, excerpts

arvadio.serve(retriever, output_mapper=excerpts, title="Policy search")
