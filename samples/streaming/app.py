import arvadio
from main import app

arvadio.serve(app, title="Incident updates", stream=True, stream_nodes=["write"])
