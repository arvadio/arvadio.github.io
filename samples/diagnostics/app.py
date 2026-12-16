import arvadio

def inventory(message: str):
    if message == "timeout":
        raise TimeoutError("Upstream request timed out")
    if message == "format":
        try:
            int("unavailable")
        except ValueError as cause:
            raise RuntimeError("Invalid upstream value") from cause
    return "The stock check completed."

arvadio.serve(inventory, title="Stock check",
              suggestions=["timeout", "format", "retry"])
