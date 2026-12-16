import os
import arvadio
from fastapi import FastAPI

def answer(text):
    user = arvadio.current_principal()
    return f"Signed in to {user.tenant}"

def authorize(user, operation):
    return "support" in user.roles and operation in {
        "GET /api/config", "GET /api/chats", "POST /api/chats",
        "GET /api/chat", "POST /api/run", "GET /api/events", "POST /api/stop"
    }

policy = arvadio.Production(
    authenticate=arvadio.oidc_identity(
        os.environ["OIDC_ISSUER"], os.environ["OIDC_AUDIENCE"],
        os.environ["OIDC_JWKS"],
    ),
    authorize=authorize, graph_version="support-v1",
)
ui = arvadio.create_app(answer, storage="records.sqlite", production=policy)

from contextlib import asynccontextmanager

@asynccontextmanager
async def lifecycle(app):
    async with ui.router.lifespan_context(ui):
        yield

api = FastAPI(lifespan=lifecycle)
api.mount("/assistant", ui)
