import arvadio
from main import model

arvadio.serve(model, title="Model evaluation", stream=True)
