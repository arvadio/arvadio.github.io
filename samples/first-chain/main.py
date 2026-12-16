from langchain_core.prompts import ChatPromptTemplate
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langchain_core.output_parsers import StrOutputParser

prompt = ChatPromptTemplate.from_template("Translate into French: {text}")
model = FakeListChatModel(responses=["Bonjour !"])
chain = prompt | model | StrOutputParser()

if __name__ == "__main__":
    print(chain.invoke("Hello!"))
