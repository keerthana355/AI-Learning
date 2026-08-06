from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(model = "llama-3.1-8b-instant", temperature = 0)

messages = [
    SystemMessage(content = "Your are an AI Expert"),
    HumanMessage(content = "Explain LangChain in 10 words")
]

response = model.invoke(messages)

print(response.content)