from typing import TypedDict, List
from langchain_core.documents import Document

# LangGraph RAG State
# question: str
# documents: List[Document]
# answer: str
class RAGState(TypedDict):
    question: str
    documents: List[Document]
    answer: str
