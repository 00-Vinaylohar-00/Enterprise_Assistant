from app.retriever.retriever import retrive_documents



retrived_chunks=retrive_documents(query=input(""))

print(len(retrived_chunks))

for i , chunk in enumerate(retrived_chunks, start=1):
    print("="*60)
    print(f"chunk{i}")
    print("="*60)
    print(chunk.page_content)
