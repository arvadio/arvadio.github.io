from time import sleep
import arvadio

def status(question: str):
    yield "Searching the incident log… "
    sleep(0.2)
    yield "Search recovered at 09:40 UTC. "
    sleep(0.2)
    yield f"Your question was **{question}**."

arvadio.serve(status, storage="incident.sqlite", title="Status desk")
