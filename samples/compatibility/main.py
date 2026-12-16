from langchain_core.runnables import RunnableLambda, RunnableParallel

chain = RunnableParallel(
    words=RunnableLambda(lambda text: len(text.split())),
    characters=RunnableLambda(len),
)
