import arvadio
from main import chain

arvadio.serve(chain, title="Service desk", stream=False)
