import os
from crewai import LLM

# Read model from environment (fallback safe)
MODEL_NAME = os.getenv(
    "MODEL",
    "groq/llama-3.3-70b-versatile"
)

groq_llm = LLM(
    model=MODEL_NAME,
    temperature=0,
    max_tokens=256  # keep low to control cost
)
