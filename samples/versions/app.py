import arvadio
arvadio.serve(lambda text: f"Running {arvadio.__version__}", share=False)
