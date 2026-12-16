import re
from langgraph.func import entrypoint, task

@task
def normalize(text: str) -> str:
    return re.sub(r"[^A-Z0-9]", "", text.upper())

@entrypoint()
def catalog(text: str) -> dict:
    sku = normalize(text).result()
    stock = {"CB104": 12, "ST208": 0}
    answer = f"{stock[sku]} units available" if sku in stock else "Unknown SKU"
    return {"request": text, "answer": answer}

def history(state):
    return [("user", state["request"]), ("assistant", state["answer"])]
