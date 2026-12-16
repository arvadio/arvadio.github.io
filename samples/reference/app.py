import arvadio

def measure(prompt: str) -> str:
    return f"{len(prompt)} characters"

arvadio.serve(measure, title="Character count", max_chars=2000)
