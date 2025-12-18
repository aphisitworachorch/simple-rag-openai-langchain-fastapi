from langgraph.graph import StateGraph, END
from langchain_postgres import PGVector
from configuration.config import EMBEDDINGS, LLM, COLLECTION_NAME, CONNECTION
from type.state import RAGState

# Load Vector DB
vectordb = PGVector(
    embeddings=EMBEDDINGS,
    connection=CONNECTION,
    collection_name=COLLECTION_NAME,
)

# Create Retriever
retriever = vectordb.as_retriever(search_kwargs={"k": 6})

# --- Nodes ---
def retrieve(state: RAGState):
    docs = retriever.invoke(state["question"])
    return {"documents": docs}

# Generate Answer
def generate_answer(state: RAGState):
    context = "\n\n".join(d.page_content for d in state["documents"])

    prompt = f"""
Context:
{context}

Question:
{state['question']}
"""

    system_prompt = f"""
    System Role: Retrieval-Augmented QA Engine

Rules:
- Use ONLY the provided context to answer.
- Do NOT rely on prior knowledge.
- Do NOT infer missing information.
- If the context is insufficient, answer exactly: "I don't know".
"""

    conversation = [{
        "role":"system",
        "content": system_prompt
    },{
        "role":"user",
        "content": prompt
    }]

    response = LLM.invoke(conversation)

    return {"answer": response.content}


# --- Build Graph ---
graph = StateGraph(RAGState)

graph.add_node("retrieve", retrieve)
graph.add_node("answer", generate_answer)

graph.set_entry_point("retrieve")
graph.add_edge("retrieve", "answer")
graph.add_edge("answer", END)

rag_app = graph.compile()