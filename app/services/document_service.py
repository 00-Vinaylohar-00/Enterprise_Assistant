from pathlib import Path

RAW_DATA_PATH = Path("data/raw")

def get_uploaded_files():
    if not RAW_DATA_PATH.exists():
        return []
    
    return[
        file.name
        for file in RAW_DATA_PATH.glob("*.pdf")
    ]

def find_relevant_file(question:str):
    
    files=get_uploaded_files()
    
    if not files:
        return None
    
    if len(files)==1:
        return files[0]
    
    question_lower = question.lower()
    
    for file_name in files:
        file_stem = Path(file_name).stem.lower()
        
        file_words=(
            file_stem.replace("_"," ").replace("-"," ")
        )
        
        words= file_words.split()
        
        matches=[
        word for word in words if len(word)> 2
        and word in question_lower
        ]
        
        if matches:
            return file_name
    
    return None