from dotenv import load_dotenv
import os 
load_dotenv()

OPEN_API_KEY=os.getenv("OPENAI_API_KEY")

if not OPEN_API_KEY:
    raise ValueError("OPENAI_API_KEY is missing.Please check your .env file.")

# open ai key creadits over
MODEL_NAME=os.getenv("MODEL_NAME","gpt-4.1-mini")
EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "text-embedding-3-small"
)

CHROMA_DB_PATH=os.getenv("CHROMA_DB_PATH","chroma_db")

Top_K=int(os.getenv("Top_K",5))

FASTAPI_URL = "http://127.0.0.1:8000/ask"

Max_file_size=int(os.getenv("Max_file_size",20))