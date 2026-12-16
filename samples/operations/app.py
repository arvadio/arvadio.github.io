import arvadio

def check(question):
    return "Application path reached."

arvadio.serve(check, storage="pilot.sqlite", share=False)
