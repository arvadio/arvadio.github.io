def app(question):
    return "Billing" if "invoice" in question.lower() else "Support"
