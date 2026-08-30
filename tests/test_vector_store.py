from app.loaders.pdf_loader import load_documents
from app.chains.text_splitter import split_documents
from app.vector_store.chroma_store import create_vector_store


documents=load_documents("data/documents")

chunks=split_documents(documents)

vector_store= create_vector_store(chunks)

print("Vector Store Created Succesfully")

print(f"Total Chunks Stored: {len(chunks)}")

collection = vector_store.get(
    include=["documents", "metadatas", "embeddings"]
)

print(collection.keys())

print(collection["documents"][0])

print(collection["metadatas"][0])

print(collection["embeddings"])

print("Number of embeddings :", len(collection["embeddings"]))

print("Embedding dimension :", len(collection["embeddings"][0]))