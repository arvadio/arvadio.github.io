import arvadio
import json
import platform
from importlib.metadata import version, PackageNotFoundError

report = {"python": platform.python_version()}
for name in ("arvadio", "langchain-core", "langgraph", "fastapi"):
    try:
        report[name] = version(name)
    except PackageNotFoundError:
        report[name] = "absent"
def versions(question):
    return json.dumps(report, indent=2)

arvadio.serve(versions, host="127.0.0.1", history="browser")
