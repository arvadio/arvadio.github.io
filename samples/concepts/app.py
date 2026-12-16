import arvadio

def normalize(prompt: str):
    return " ".join(prompt.split()).lower()

arvadio.serve(normalize, title="Text cleanup")
