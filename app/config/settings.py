from dotenv import load_dotenv
import os 
load_dotenv()
GEMINI_API_KEY=os.getenv("My_Project_Key")
if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY is missing.Please check your .env file.")

'''
OPEN_API_KEY=os.getenv("OPENAI_API_KEY")

if not OPEN_API_KEY:
    raise ValueError("OPENAI_API_KEY is missing.Please check your .env file.")

# open ai key creadits over
MODEL_NAME=os.getenv("MODEL_NAME","gpt-4.1-mini")
EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "text-embedding-3-small"
)'''

MODEL_NAME=os.getenv("MODEL_NAME","gemini-2.5-flash")
EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "gemini-embedding-001")

CHROMA_DB_PATH=os.getenv("CHROMA_DB_PATH","chroma_db")

Top_K=int(os.getenv("Top_K",3))

FASTAPI_URL = "http://127.0.0.1:8000/ask"

Max_file_size=int(os.getenv("Max_file_size",20))