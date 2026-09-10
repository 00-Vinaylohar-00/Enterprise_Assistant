from pathlib import Path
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
    
    if not documents:
        raise ValueError("No documents provided.")
    
    print("Received documents:", len(documents))
    
    for doc in documents:
        source=doc.metadata.get("source")
            
        if source:
            doc.metadata["file_name"]=Path(source).name
            
    print("First document:", documents[0].page_content[:100] if documents else "No documents")
    
    print("First document file:",documents[0].metadata.get("file_name")) 

    vector_store = Chroma(
        persist_directory=CHROMA_DB_PATH,
        embedding_function=embedding_model
    )

    vector_store.add_documents(documents)

    return vector_store



