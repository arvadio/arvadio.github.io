import arvadio

def check(prompt):
    return f"Arvadio {arvadio.__version__} received your message."

arvadio.serve(check, title="Connection check")
