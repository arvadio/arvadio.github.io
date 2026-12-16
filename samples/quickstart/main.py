from langchain_core.runnables import RunnableLambda

def checklist(change):
    items = ["Verify the release owner", "Run regression tests"]
    if "migration" in change.lower():
        items.append("Test rollback with a recent backup")
    return "## Release checklist\n\n" + "\n".join(f"- {item}" for item in items)

workflow = RunnableLambda(checklist)
