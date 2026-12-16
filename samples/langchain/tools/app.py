import arvadio
from main import app

arvadio.serve(app, title="Delivery estimates", suggestions=["Standard", "Express"])
