import arvadio

catalog = {mode: arvadio.get_tools(mode) for mode in ("off", "components", "full")}

def inspect_tools(mode):
    if mode not in ("off", "components", "full"):
        return "Choose off, components or full."
    names = [t["function"]["name"] for t in catalog[mode]]
    return ", ".join(names) or "No display tools"

arvadio.serve(inspect_tools, suggestions=["off", "components", "full"])
