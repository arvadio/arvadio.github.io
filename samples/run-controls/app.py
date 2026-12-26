import time
import arvadio

def report(question):
    for day in ("Monday", "Tuesday", "Wednesday"):
        yield f"{day} checked.\n\n"
        time.sleep(1)  # Simulate waiting for each independent read.

arvadio.serve(report, stream=True, allow_regenerate=True)
