import arvadio
from pydantic import BaseModel, Field

class Queue(BaseModel):
    count: int = Field(ge=0)

catalog = arvadio.ComponentRegistry().register(
    "support.queue", schema=Queue,
    render=lambda q: {"id": "waiting", "type": "text",
                      "props": {"text": f"{q.count} waiting"}},
    description="Number of tickets waiting", example={"count": 3},
)
def preview(question):
    view = catalog.preview("support.queue", {"count": 3})
    return view["props"]["text"]

arvadio.serve(preview, generative_ui="components", components=catalog)
