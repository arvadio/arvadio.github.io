import arvadio
from main import chain

arvadio.serve(
    chain,
    output_mapper=lambda r: f"{r['words']} words · {r['characters']} characters",
)
