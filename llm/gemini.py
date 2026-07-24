from crewai import LLM

from config import GOOGLE_API_KEY
from config import MODEL_NAME

llm = LLM(
    model=f"gemini/{MODEL_NAME}",
    api_key=GOOGLE_API_KEY,
    temperature=0.1
)