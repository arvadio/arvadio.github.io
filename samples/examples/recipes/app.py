import arvadio

def lookup(service):
    return {"owner": {"search": "Catalog", "auth": "Identity"}.get(service)}

def present(record):
    return record["owner"] or "Check the service name."

arvadio.serve(lookup, input_mapper=lambda s: s.strip().lower(),
              output_mapper=present, suggestions=["Search", "Auth"])
