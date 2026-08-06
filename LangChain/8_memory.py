# #-------------LLM doe not have memory--------------------------
# from dotenv import load_dotenv
# from langchain_groq import ChatGroq

# load_dotenv()

# llm = ChatGroq(
#     model = "llama-3.1-8b-instant", 
#     temperature = 0
# )

# response = llm.invoke("My name is Sangeetha")
# print(response.content)

# response2 = llm.invoke("What is my name")
# print(response2.content)


#-------------Manual Memory Creation----------------------------
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage

load_dotenv()

llm = ChatGroq(
    model = "llama-3.1-8b-instant", 
    temperature = 0
)

chat_history = []

user_message = "My name is Keerthana"
chat_history.append(HumanMessage(content=user_message))  # chat_history = [HumanMessage = "My name is Keerthana"]

response = llm.invoke(chat_history)
chat_history.append(AIMessage(content=response.content))  # chat_history = [HumanMessage = "My name is Keerthana",
                                                          #                 AIMessage = Nice to meet you, Keerthana. Is there something I can help you with today?]

user_message = "What is my name?"
chat_history.append(HumanMessage(content=user_message))  # chat_history = [HumanMessage = "My name is Keerthana",
                                                         #                AIMessage = "Nice to meet you, Keerthana. Is there something I can help you with today?",
                                                         #                HumanMessage = "What is my name?" ]
response = llm.invoke(chat_history)
chat_history.append(AIMessage(content=response.content)) # chat_history = [HumanMessage = "My name is Keerthana",
                                                         #                AIMessage = "Nice to meet you, Keerthana. Is there something I can help you with today?",
                                                         #                HumanMessage = "What is my name?",
                                                         #                AIMessage = "Your name is Keerthana ]
print(response.content)
print(chat_history)
