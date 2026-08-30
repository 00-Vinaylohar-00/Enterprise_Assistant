from pydantic import BaseModel

class QuestionRequest(BaseModel):
    question:str

class Source(BaseModel):
    file:str
    page:int

class AnswerResponse(BaseModel):
    answer:str
    sources:list[Source]