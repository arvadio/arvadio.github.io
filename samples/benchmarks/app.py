import arvadio

def control(prompt):
    yield "Received "
    yield prompt

arvadio.serve(control, stream=True)
