import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_ollama import ChatOllama

load_dotenv(override=True)

USE_LOCAL_MODEL = os.getenv("USE_LOCAL_MODEL", "false").strip().lower() == "true"

google_llm = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite")
qwen_llm = ChatOllama(model="qwen3.5:4b-mlx", reasoning=False)
llm = qwen_llm if USE_LOCAL_MODEL else google_llm