from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_postgres import PGVector
from langchain_text_splitters import RecursiveCharacterTextSplitter

from configuration.config import EMBEDDINGS, COLLECTION_NAME, CONNECTION

# Ingest PDF
def ingest_pdf(pdf_path: str):
    try:
        # 1. Load PDF
        loader = PyPDFLoader(pdf_path)
        docs = loader.load()

        # 2. Split text (critical)
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=5000,
            chunk_overlap=1000
        )
        chunks = splitter.split_documents(docs)

        # 3. Store to Vector DB
        vector = PGVector(
            embeddings=EMBEDDINGS,
            connection=CONNECTION,
            collection_name=COLLECTION_NAME,
        )

        # Add chunks to vector DB
        vector.add_documents(chunks)

        print(f"Ingested {len(chunks)} chunks")
    except Exception as e:
        print(e)

# Run Ingest (Path Traversal)
def run_ingest():
    path = Path("data")
    for file in path.iterdir():
        ingest_pdf(file)