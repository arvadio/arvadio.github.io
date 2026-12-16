import arvadio
from main import chain

arvadio.serve(chain, title="French tutor", suggestions=["Hello!"])
