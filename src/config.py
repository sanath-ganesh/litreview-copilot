# src/config.py
import os
from dotenv import load_dotenv

load_dotenv()

OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "ollama/llama3.2")
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY", "")

# Shared LLM instance used by all agents
LOCAL_LLM = LLM(
    model=OLLAMA_MODEL,
    base_url=OLLAMA_BASE_URL,
    temperature=0.2,   # deterministic-ish for research-style output
    max_tokens=2048
)


# Default values for ranking (can be tuned or updated via feedback)
PAPER_RANKER_WEIGHTS = {
    "relevance": 0.5,
    "recency": 0.3,
    "source": 0.2
}