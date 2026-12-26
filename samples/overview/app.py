import arvadio

def route(question):
    return "Billing team" if "invoice" in question.lower() else "Support team"

arvadio.serve(route, suggestions=["Where is my invoice?"])
