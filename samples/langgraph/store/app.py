import arvadio
from main import app

arvadio.serve(app, title="Team glossary", suggestions=["SLA"])
