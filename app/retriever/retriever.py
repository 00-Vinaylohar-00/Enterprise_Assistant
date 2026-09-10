from langchain_chroma import Chroma
from app.embeddings.embedding_model import embedding_model
from app.config.settings import CHROMA_DB_PATH, Top_K

vector_store=Chroma(
    persist_directory=CHROMA_DB_PATH,
    embedding_function=embedding_model
)

RELEVANCE_THRESHOLD = 1.5

def retrieve_documents(query: str,file_name: str | None=None):
    if file_name:
        results= vector_store.similarity_search_with_score(
        query=query,
        k=Top_K,
        filter={
            "file_name": file_name
        }
    )
    
    else:
        results= vector_store.similarity_search_with_score(
            query=query,
            k=Top_K
        )
        
    for doc,score in results:
        print(
            f"File:{doc.metadata.get('file_name')},"
            f"Page:{doc.metadata.get('page')},"
            f"Score:{score}"
        )
    documents = [doc for doc, score in results
                 if score <= RELEVANCE_THRESHOLD]    
        
    return documents
