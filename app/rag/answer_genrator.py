from app.llm.openai_client import client
from app.config.settings import MODEL_NAME


def genrator_llm_answer(prompt:str):
    response=client.responses.create(
        model=MODEL_NAME,
        input=prompt
    )
    
    return response.output_text


    
    
    