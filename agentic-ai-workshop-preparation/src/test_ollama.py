# file: test_ollama.py
from langchain_ollama import ChatOllama

llm = ChatOllama(model="mistral:latest")
resp = llm.invoke("Hello from Ollama via LangChain! Keep it to one sentence.")
print(resp.content)