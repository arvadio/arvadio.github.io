import arvadio

def answer(text):
    return "Support received your request."

arvadio.serve(answer, share=False, title="Support desk")
