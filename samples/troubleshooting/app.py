import time
import arvadio

def probe(prompt):
    yield "First line.\n\n"
    time.sleep(0.4)
    yield "Last line."

arvadio.serve(probe, title="Streaming check")
