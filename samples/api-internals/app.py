import arvadio

def lookup(service):
    return {"service": service, "owner": {"search": "Catalog"}.get(service)}

def present(result):
    return result["owner"] or "No team is registered for that service."

arvadio.serve(lookup, input_mapper=lambda s: s.strip().lower(),
              output_mapper=present, title="Team directory",
              suggestions=["Search", "Payments"])
