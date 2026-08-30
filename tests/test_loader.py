from app.loaders.pdf_loader import load_documents

documents=load_documents("data/documents")

print(f"Total Documents:{len(documents)}")

print("\nFirst Document\n")

print(documents[0])

print("="*60)
print("page Content")
print("="*60)

print(documents[0].page_content)

print("\n")

print("="*60)
print("Metadata")
print("="*60)
print(documents[0].metadata)