from langchain_ollama import ChatOllama

model = ChatOllama(model="qwen2.5:3b")

response = model.invoke("Who are you in one sentence?")
print(response.content)


