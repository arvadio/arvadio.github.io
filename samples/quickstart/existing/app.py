from main import app
import arvadio

arvadio.serve(agent=app, stream=True, threads=True)
