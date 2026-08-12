import os

from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")

PINECONE_INDEX_NAME = os.getenv(
    "PINECONE_INDEX_NAME",
    "legixo-rag",
)

PINECONE_NAMESPACE = os.getenv(
    "PINECONE_NAMESPACE",
    "legixo",
)

CHAT_MODEL = os.getenv(
    "CHAT_MODEL",
    "llama-3.3-70b-versatile-v2.1",
)

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "sentence-transformers/multi-qa-MiniLM-L6-cos-v1",
)

TOP_K = int(os.getenv("TOP_K", "5"))

MAX_RETRIES = int(os.getenv("MAX_RETRIES", "1"))

RELEVANCE_THRESHOLD = float(
    os.getenv("RELEVANCE_THRESHOLD", "0.35")
)