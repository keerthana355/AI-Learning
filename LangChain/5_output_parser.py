#-------------------StrOutputParser-------------------------------------------------
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = ChatGroq(model = "llama-3.1-8b-instant", temperature = 0)

prompt = ChatPromptTemplate.from_messages(
    [("system", "You are a powerful agent"),
    ("human", "Explain {topic} in one sentence")]
)

parser = StrOutputParser()

chain = prompt | model | parser

result = chain.invoke({"topic" : "Mobile"})

print(result)

print(type(result))


#------------------JsonOutputParser-----------------------------------------------------
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser

load_dotenv()

model = ChatGroq(model = "llama-3.1-8b-instant", temperature = 0)

prompt = PromptTemplate.from_template("""
Analyse this restaraunt review.

Review: {review}

Return only Json with these keys:
{{
"sentiment": "positive / Negative, Neutral",
"reason": "short reason",
"rating": "Rating out of 5"
}}
""")

parser = JsonOutputParser()

chain = prompt | model | parser

result = chain.invoke({"review" : "The taste of the food was good but delivered late, I am giving rating 3"})

print(result)

