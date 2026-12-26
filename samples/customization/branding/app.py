import arvadio

def lookup(order):
    status = {"A104": "Packed", "B225": "In transit"}
    return status.get(order.strip().upper(), "Order not found.")

arvadio.serve(lookup, brand="Northwind", title="Order help", description="Enter your order number.", suggestions=["A104", "B225"])
