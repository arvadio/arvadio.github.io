import arvadio

def health_reply(prompt):
    return "The model endpoint is ready for testing."

arvadio.serve(health_reply, port=8800, open_browser=False, share=False)
