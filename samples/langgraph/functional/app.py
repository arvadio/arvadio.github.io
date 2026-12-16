import arvadio
from main import catalog, history

arvadio.serve(catalog, input_mapper=str, history_mapper=history,
              title="Inventory lookup", suggestions=["CB-104", "ST 208"])
