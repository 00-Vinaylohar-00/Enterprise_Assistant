from fastapi import APIRouter, HTTPException, UploadFile, File
from app.api.schemas import QuestionRequest,AnswerResponse
from app.rag.rag_chain import generate_answer
from app.services.upload_service import upload_pdf


router=APIRouter()

@router.post("/ask",response_model=AnswerResponse)

def ask_question(request:QuestionRequest):
    
    try:
        return generate_answer(request.question)
    
    except Exception as e:
        print(f"Error while generating answer:{e}")
        
        raise HTTPException(
            status_code=500,
            detail="Unable to genrate answer. Please try again later."
        )
    
@router.get("/health")
def health_check():
    return {"status": "ok"}

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    status,message= upload_pdf(file)
    
    return{
        "status": status,
        "message":message
    }