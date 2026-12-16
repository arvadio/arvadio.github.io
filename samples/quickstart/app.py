import arvadio

orders = {"A104": "Packed", "B225": "In transit"}

def track(message: str) -> str:
    order_id = message.strip().upper()
    return orders.get(order_id, "Check the order ID on your receipt.")

arvadio.serve(track, title="Order lookup", suggestions=["A104", "B225"])
