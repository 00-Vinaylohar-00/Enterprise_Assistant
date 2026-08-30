from openai import OpenAI
from app.config.settings import OPEN_API_KEY, MODEL_NAME

client = OpenAI(api_key=OPEN_API_KEY)

def ask_gpt(prompt:str):
    response= client.responses.create(
        model=MODEL_NAME,
        input=prompt,
    )
    
    return response.output_text

# Note this file is before our rag pipeline creation 
# we are directly calling application to ask_gpt to openai before rag