import arvadio

sales = {"Oct": 36600, "Nov": 38300, "Dec": 42800}

def lookup(message: str) -> str:
    month = message.strip().title()
    if month not in sales:
        return "Choose Oct, Nov or Dec."
    return f"{month} revenue was ${sales[month]:,}."

arvadio.serve(lookup, title="Meridian", suggestions=list(sales))
