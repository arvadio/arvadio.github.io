import arvadio

required = {t["function"]["name"] for t in arvadio.get_tools("components")}

def compare(model_tools):
    advertised = set(model_tools.split())
    missing = required - advertised
    if missing:
        return "Missing tools: " + ", ".join(sorted(missing))
    return "Component tool present. Check argument support next."

arvadio.serve(compare, suggestions=["lookup_order", "lookup_order render_ui"])
