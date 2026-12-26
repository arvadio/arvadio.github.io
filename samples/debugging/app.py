import arvadio

def lookup(sku):
    if sku.strip() == "timeout":
        raise TimeoutError("Simulated inventory timeout")
    return "Inventory service reachable"

arvadio.serve(lookup, debug=True, host="127.0.0.1")
