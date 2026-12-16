import arvadio
from main import app

arvadio.serve(app, title="Stock check", suggestions=["A10, B20, C30"])
