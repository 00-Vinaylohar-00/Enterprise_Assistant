
from langchain_openai import OpenAIEmbeddings

from langchain_core.documents import Document

from app.config.settings import OPEN_API_KEY,EMBEDDING_MODEL


embedding_model= OpenAIEmbeddings(
    api_key=OPEN_API_KEY,
    model= EMBEDDING_MODEL
)


def create_embeddings(documents:list[Document]):
    
    if not documents:
        raise ValueError("No Documents provided for embedding.")
    
    text=[
        doc.page_content for doc in documents
    ]

    embeddings=embedding_model.embed_documents(text)
    
    return embeddings