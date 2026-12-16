import arvadio

def welcome(text):
    return "Your support request is ready for review."

arvadio.serve(welcome, brand="Harbor", title="Harbor service desk",
              accent="#87c5ff", placeholder="Describe the request", share=False)
