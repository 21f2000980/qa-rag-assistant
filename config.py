import os
from dotenv import load_dotenv

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

PDF_PATH = "data/RegsNavyIV.pdf"

VECTOR_STORE_PATH = "vector_store"

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

TOP_K = 3

LLM_MODEL = "gemini-2.5-flash"

EMBEDDING_MODEL = "models/text-embedding-004"