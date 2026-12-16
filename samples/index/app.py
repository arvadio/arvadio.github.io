import arvadio
from main import app

arvadio.serve(app, title="Support desk")
