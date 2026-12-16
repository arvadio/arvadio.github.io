import arvadio
from main import chain

arvadio.serve(chain, title="Policy assistant", suggestions=["How long do returns take?"])
