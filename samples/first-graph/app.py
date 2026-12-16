import arvadio
from main import graph

arvadio.serve(graph, title="Welcome", placeholder="Enter your name")
