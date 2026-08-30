from langchain_chroma import Chroma 
from langchain_core.documents import Document
from app.config.settings import CHROMA_DB_PATH
from app.embeddings.embedding_model import embedding_model

def create_vector_store(documents:list[Document]): # without frontend
    
    if not documents:
        raise ValueError("No documents provided.")
    
    
    vector_store = Chroma.from_documents(
        documents=documents,
        embedding=embedding_model,
        persist_directory=CHROMA_DB_PATH
    )

    return vector_store

def add_documents_to_vector_store(documents): #After Fronntend
    
    
    print("Received documents:", len(documents))
    print("First document:", documents[0].page_content[:100] if documents else "No documents")


    vector_store = Chroma(
        persist_directory=CHROMA_DB_PATH,
        embedding_function=embedding_model
    )

    vector_store.add_documents(documents)

    return vector_store



