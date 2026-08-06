#-------------------Prompt Templates-------------------------------------------------------------------------------------------------

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate

load_dotenv()
model = ChatGroq(model = "llama-3.1-8b-instant", temperature = 0)

prompt = PromptTemplate.from_template(
    "Explain {topic} in 2 lines"
)

query = prompt.invoke({"topic": "LangChain"})

print(query.text)

response = model.invoke(query)

print(response.content)




#-----------------ChatPromptTemplates------------------------------------------------------
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate


load_dotenv()
model = ChatGroq(model = "llama-3.1-8b-instant", temperature = 0)

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful teacher."),
    ("human", "Explain {topic}.")
])

messages = prompt.invoke({"topic": "LangChain"})

response = model.invoke(messages)
print(response.content)