import os 

def extract_sources(documents):
    sources=[]
    seen=set()
    
    for doc in documents:
        file=os.path.basename(doc.metadata["source"])
        page=doc.metadata["page"]+1
        
        key = (file,page)
        
        if key not in seen:
            sources.append({
                "file": file,
                "page":page
            })
            
            seen.add(key)
        
    return sources