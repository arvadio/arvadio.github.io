from main import graph
import arvadio

arvadio.serve(graph, share=False, storage="sidebar.sqlite", title="Order review")
