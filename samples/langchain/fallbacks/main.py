from langchain_core.runnables import RunnableLambda

def primary(prompt):
    if "simulate" in prompt.lower():
        raise TimeoutError("Maintenance window")
    return f"Draft request received: {prompt}"

def fallback(prompt):
    return "Drafting is unavailable. Save the case for manual review."

chain = RunnableLambda(primary).with_fallbacks(
    [RunnableLambda(fallback)], exceptions_to_handle=(TimeoutError,)
)
