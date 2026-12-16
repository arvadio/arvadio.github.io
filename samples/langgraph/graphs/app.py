import arvadio
from main import app

arvadio.serve(app, title="Shift handover", placeholder="Add an update")
