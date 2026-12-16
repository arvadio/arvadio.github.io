from main import app
import arvadio

api = arvadio.create_app(agent=app, title="Assistant")
