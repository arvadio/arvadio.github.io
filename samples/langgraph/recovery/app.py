import arvadio
from main import app

arvadio.serve(app, title="Draft review", allow_regenerate=True)
