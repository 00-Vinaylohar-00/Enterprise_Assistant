# Enterprise Knowledge Assistant

An AI-powered Enterprise Knowledge Assistant that allows users to upload PDF documents and ask questions about their content.

The application uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from uploaded documents and generate answers using an LLM.

---

## Features

- Upload PDF documents
- PDF file validation
- PDF text extraction
- Text chunking
- Vector embeddings
- ChromaDB vector storage
- Similarity-based document retrieval
- LLM-based answer generation
- Source and page references
- Conversation history
- Duplicate PDF protection
- Streamlit frontend
- FastAPI backend
- Dockerized frontend and backend
- Persistent ChromaDB storage
- Environment-based API key configuration
- Backend health-check endpoint

---

## Technology Stack

- Python
- FastAPI
- Streamlit
- LangChain
- OpenAI
- ChromaDB
- Docker
- Docker Compose

---

## Project Architecture

The application consists of two main services:

```text
                    User
                     |
                     v
          +--------------------+
          | Streamlit Frontend |
          |      Port 8501     |
          +---------+----------+
                    |
                    | HTTP
                    v
          +--------------------+
          |   FastAPI Backend  |
          |      Port 8000     |
          +---------+----------+
                    |
                    v
             +-------------+
             |  RAG Chain  |
             +------+------+
                    |
             +------+------+
             |             |
             v             v
        +---------+    +---------+
        | ChromaDB|    |  OpenAI |
        |Retriever|    |   LLM   |
        +---------+    +---------+

## Project Flow

PDF Upload
   ↓
PDF Loader
   ↓
Text Splitting
   ↓
Embeddings
   ↓
ChromaDB
   ↓
User Question
   ↓
Similarity Search
   ↓
Relevant Chunks
   ↓
Prompt Builder
   ↓
LLM
   ↓
Answer + Sources

## How to Run

Create a `.env` file and add:

OPENAI_API_KEY=your_api_key

Build and start the application:

docker compose up --build

Frontend:
http://localhost:8501

Backend:
http://localhost:8000


## Project Structure

app/
├── api/
├── chains/
├── config/
├── embeddings/
├── frontend/
├── loaders/
├── llm/
├── memory/
├── prompts/
├── rag/
├── retriever/
├── services/
└── vector_store/

Main.py
requirements.txt
docker-compose.yml
Dockerfile.fastapi
Dockerfile.streamlit