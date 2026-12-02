from functools import lru_cache
from langchain_ollama import ChatOllama
from app.config import settings 
@lru_cache(maxsize=1)
def get_llm()-> ChatOllama:
    return ChatOllama(
        model=settings.OLLAMA_MODEL,
        base_url=settings.OLLAMA_BASE_URL,
        verbose=True,
        temperature=0,        # deterministic SQL
        num_ctx=8192,         # context window
        keep_alive="30m"
    )
