from pathlib import Path
import shutil
from app.config.settings import Max_file_size
from app.loaders.pdf_loader import load_pdf
from app.chains.text_splitter import split_documents
from app.vector_store.chroma_store import add_documents_to_vector_store

Max_file_size=Max_file_size*1024*1024

raw_data_path = Path("data/raw")

def validate_pdf(uploaded_file):
    if uploaded_file is None:
        return False,"No PDF file was uploaded."
    
    file_name = (
       uploaded_file.filename
       if hasattr(uploaded_file,"filename")
       else uploaded_file.name
    )
    
    file_size= (
        uploaded_file.size
        if hasattr(uploaded_file,"size")
        else None
    )
    
    if not file_name.lower().endswith(".pdf"):
        return False,"only PDF files are allowed."
    if file_size is not None and file_size > Max_file_size:
        return False,"File size exceeds the maximum limit of 20 MB."
    
    return True,"PDF validation successful."


def save_pdf(uploaded_file):
    
    raw_data_path.mkdir(parents=True, exist_ok=True)
    
    file_name = (
        uploaded_file.filename
        if hasattr(uploaded_file, "filename")
        else uploaded_file.name
    )

    file_path= raw_data_path/file_name
    
    if file_path.exists():
        raise FileExistsError(
            f"{file_name} has already been uploaded. "
        )
    
    with open(file_path, "wb") as file:
        if hasattr(uploaded_file,"file"):
            shutil.copyfileobj(uploaded_file.file,file)
        else:
            shutil.copyfileobj(uploaded_file,file)
    
    return file_path

def upload_pdf(uploaded_file):
    
    status,message=validate_pdf(uploaded_file)
    
    if not status:
        return False,message
    try:
        file_path=save_pdf(uploaded_file)
        
    except FileExistsError:
        return False,"This PDF has already been uploaded. "
    
    try:
        documents=load_pdf(file_path)
        
        if not documents or all(not doc.page_content.strip() for doc in documents):
            
            file_path.unlink(missing_ok=True)
            
            return False, "The uploaded PDF contains no selectable text. It appears to be a scanned/image-based PDF, which is not supported yet."
        
        print("Document:",len(documents))
            
        chunks=split_documents(documents)
        print("chunks:",len(chunks))
        
        for chunk in chunks:
            chunk.metadata["file_name"] = file_path.name
        
        add_documents_to_vector_store(chunks)
        
        return True,"PDF uploaded successfully"

    except Exception as e:
        
        file_path.unlink(missing_ok=True)
        
        print(f"Error while processing PDF: {e}")
        
        return False, "unable to process the PDF. Please try again."
    
    
    
    