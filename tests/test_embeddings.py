from app.loaders.pdf_loader import load_documents 
from app.chains.text_splitter import split_documents
from app.embeddings.embedding_model import create_embeddings


documents=load_documents("data/documents")

chunks=split_documents(documents)

embeddings=create_embeddings(chunks)

print(f"Toatal chunks: {len(chunks)}")

print(f"Toatl Embeddings :{len(embeddings)}")

print(len(embeddings[0]))