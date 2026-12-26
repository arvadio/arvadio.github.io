import arvadio

def lookup(order):
    status = {"A104": "Packed", "B225": "In transit"}
    return status.get(order.strip().upper(), "Order not found.")

arvadio.serve(lookup, placeholder="Enter an order ID, e.g. A104", max_chars=40, suggestions=["B225"])
