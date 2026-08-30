from app.loaders.pdf_loader import load_documents
from app.chains.text_splitter import split_documents

documents=load_documents("data/documents")
print(f"Document Loaded: {len(documents)}")

chunks=split_documents(documents)

print(f"Chunks Created: {len(chunks)}")

print("\nFirst Chunk\n")

print("="*60)
print(f"First Chunk Lengeth : {len(chunks[0].page_content)}")
print("="*60)

print("=" * 60)
print(f"Second Chunk Length: {len(chunks[1].page_content)}")
print("=" * 60)

print(chunks[0].page_content[:300])
print(chunks[1].page_content[:300])

print("\nMeta")

print(chunks[0].metadata)
print(chunks[1].metadata)

for i, chunk in enumerate(chunks):
    print(
        f"Chunk {i+1:02d} | "
        f"Page: {chunk.metadata['page']} | "
        f"Length: {len(chunk.page_content)}"
    )