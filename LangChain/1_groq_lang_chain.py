from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

model = ChatGroq(model = "llama-3.1-8b-instant", temperature = 0)
response = model.invoke("Tell me about your self in 10 words?")
print(response.content)