import arvadio
arvadio.serve(lambda question: f"Received {question}", share=False, storage="chat.sqlite")
