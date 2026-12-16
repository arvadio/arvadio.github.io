import arvadio
from main import app, conn

arvadio.serve(app, db=conn, title="Shift handover", storage=".arvadio/shift.sqlite")
