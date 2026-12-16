from os import environ
from langchain.chat_models import init_chat_model

model = init_chat_model(environ["CHAT_MODEL"])

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

prompt = ChatPromptTemplate.from_messages([
    ("system", "Write release notes for {audience}. Use short bullets. Preserve version numbers."),
    ("human", "{changes}"),
])
release_notes = prompt | model | StrOutputParser()
