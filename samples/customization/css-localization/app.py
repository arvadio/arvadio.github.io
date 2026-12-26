import arvadio

def lookup(order):
    status = {"A104": "Packed", "B225": "In transit"}
    return status.get(order.strip().upper(), "Order not found.")

arvadio.serve(lookup, title="Pedidos", placeholder="Número de pedido", custom_css=".welcome h1 { letter-spacing: normal; }")
