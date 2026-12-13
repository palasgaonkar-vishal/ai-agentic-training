import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI

load_dotenv(override=True)

USE_LOCAL_MODEL = os.getenv("USE_LOCAL_MODEL", "false").strip().lower() == "true"

google_llm = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite")
qwen_llm = ChatOllama(model="qwen3.5:4b-mlx", reasoning=False)
openai_llm = ChatOpenAI(model="gpt-6-luna")

# llm = ChatOpenAI(model="gpt-6-luna", service_tier="flex")
# responses = llm.batch(["Prompt 1", "Prompt 2", "Prompt 3"])

llm = qwen_llm if USE_LOCAL_MODEL else openai_llm