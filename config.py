import os
from dotenv import load_dotenv

load_dotenv()

# API Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4o-mini")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "text-embedding-3-small")

# RAG Configuration
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 500))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", 50))
CHROMA_DIR = "./chroma_db"
DOCS_DIR = "./docs"

# Agent Configuration
SYSTEM_PROMPT = """You are a helpful AI assistant with access to a knowledge base.
When answering questions, use the provided context from the knowledge base when relevant.
If you don't know something, say so — don't make things up.
Be concise, accurate, and friendly."""

MAX_HISTORY = 20  # Messages to keep in conversation memory
