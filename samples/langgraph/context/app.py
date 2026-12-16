import arvadio
from main import app, Policy

arvadio.serve(app, context=Policy(days=30), title="Return window",
              placeholder="Days since delivery")
