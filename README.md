# Super-simple AI-driven RAG System ⚛️

### Technology Stack
- FastAPI
- PostgreSQL
- PGVector
- **LangChain with OpenAI, LangGraph, Document Extraction with PyPDF, LangChain with Vector Store (PGVector)**
- Docker

### Prerequisites
- Docker (with Docker Compose)
- PostgreSQL with PGVector Support
- **OpenAI Credentials (API Key)**

### Running Instructions
- Clone the repo
- Run `docker-compose up`
- Go to http://localhost:8000
  - for Swagger UI, go to http://localhost:8000/docs
- **For Document Ingestion**
  - Create a directory `data` in the root directory
  - Put any docs with `*.pdf` file in the `data` directory 
  - Go to http://localhost:8000/ingest

