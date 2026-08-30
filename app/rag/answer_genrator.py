# from app.llm.openai_client import client
from app.llm.gemini_client import client
from app.config.settings import MODEL_NAME

'''
def genrator_llm_answer(prompt:str):
    response=client.responses.create(
        model=MODEL_NAME,
        input=prompt
    )
    
    return response.output_text
    # its work with openai api key 
    '''

def genrator_llm_answer(prompt:str):
    response=client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )
    
    return response.text

    
    
    