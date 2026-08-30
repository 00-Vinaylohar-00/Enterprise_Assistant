from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader


def load_documents(folder_path: str):
    folder=Path(folder_path)
    
    if not folder.exists():
        raise FileNotFoundError(f'Folder not found: {folder_path}')
    
    documents=[]
    
    for pdf_file in folder.glob("*.pdf"):
        loader=PyPDFLoader(str(pdf_file))
        docs=loader.load()
        documents.extend(docs)
        
    return documents


def load_pdf(file_path:str):
    pdf_path=Path(file_path)
    
    if not pdf_path.exists():
        raise FileNotFoundError(f'pdf_path not found:{pdf_path}')
    
    loader=PyPDFLoader(str(pdf_path))
    
    documents=loader.load()
    
    return documents