from langchain_chroma import Chroma
from app.embeddings.embedding_model import embedding_model
from app.config.settings import CHROMA_DB_PATH, Top_K

vector_store=Chroma(
    persist_directory=CHROMA_DB_PATH,
    embedding_function=embedding_model
)

def retrieve_documents(query: str):
    documents= vector_store.similarity_search(
    query=query,
    k=Top_K
    )
    
    return documents
