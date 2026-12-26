import arvadio
from langchain_core.tools import tool

@tool
def stock(sku: str) -> str:
    """Look up stock for an exact product code."""
    return {"T12": "12 available"}.get(sku, "Unknown SKU")

def check(sku, config):
    return stock.invoke({"sku": sku.strip()}, config=config)

from langchain_core.runnables import RunnableLambda
arvadio.serve(RunnableLambda(check), show_tool_details=False)
