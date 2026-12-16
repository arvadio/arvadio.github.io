import arvadio

def check(prompt):
    if prompt.strip().lower() == "timeout":
        raise TimeoutError("Simulated timeout")
    return "The service is reachable."

arvadio.serve(check, title="Diagnostics")
