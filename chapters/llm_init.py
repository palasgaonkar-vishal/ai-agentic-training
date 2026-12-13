import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI

load_dotenv(override=True)

LLM_PROVIDER = os.getenv("LLM_PROVIDER", "false").strip().lower()

google_llm = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite")
qwen_llm = ChatOllama(model="qwen3.5:4b-mlx", reasoning=False)
openai_llm = ChatOpenAI(model="gpt-6-luna")


providers = {
    "local": qwen_llm,
    "openai": openai_llm,
    "google": google_llm,
}

# llm = ChatOpenAI(model="gpt-6-luna", service_tier="flex")
# responses = llm.batch(["Prompt 1", "Prompt 2", "Prompt 3"])

llm = providers.get(LLM_PROVIDER, providers["local"])