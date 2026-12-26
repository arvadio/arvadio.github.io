import arvadio

def lookup(order):
    status = {"A104": "Packed", "B225": "In transit"}
    return status.get(order.strip().upper(), "Order not found.")

arvadio.serve(
    lookup, title="Fulfillment", suggestions=["A104", "B225"],
    stream=False, threads=True, max_chars=100,
)
