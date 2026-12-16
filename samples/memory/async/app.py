import arvadio
from main import build

service = build()
try:
    arvadio.serve(
        agent=service.graph,
        async_loop=service.loop,
        storage=".arvadio/async-index.db",
        allow_regenerate=True,
    )
finally:
    service.close()
