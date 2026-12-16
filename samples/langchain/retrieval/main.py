from langchain_core.documents import Document
from langchain_core.retrievers import BaseRetriever

class Handbook(BaseRetriever):
    def _get_relevant_documents(self, query: str, *, run_manager):
        entries = [
            ("Shipping", "Shipping takes two days."),
            ("Returns", "Returns are accepted for 30 days."),
        ]
        return [
            Document(page_content=body, metadata={"source": name})
            for name, body in entries if query.strip().lower() in body.lower()
        ]

retriever = Handbook()

def excerpts(docs):
    return "\n\n".join(
        f"**{doc.metadata.get('source', 'Handbook')}** · {doc.page_content}"
        for doc in docs[:4]
    ) or "No matching policy."
