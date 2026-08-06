#------------------Runnable Sequence---------------------------------
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = ChatGroq(
    model = "llama-3.1-8b-instant", 
    temperature = 0
)

prompt = PromptTemplate.from_template(
    "Create short blong intro about {topic} in simple words."
)

parser = StrOutputParser()

chain = prompt | model | parser    #Runnable Sequence

result = chain.invoke({"topic" : "IT Industry"})

print(result)


#-----------Runnable Parallel---------------------------------
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

load_dotenv()

model = ChatGroq( model = "llama-3.1-8b-instant",temperature = 0)

parser = StrOutputParser()

summary_prompt = PromptTemplate.from_template(
    "Summarize {topic} in 3 simple lines."
)

example_prompt = PromptTemplate.from_template(
    "Give 3 real world example of {topic}"
)

quiz_prompt = PromptTemplate.from_template(
    "Give 3 quiz questions of {topic}"
)

summary_chain = summary_prompt | model | parser
example_chain = example_prompt | model | parser
quiz_chain = quiz_prompt | model | parser
~
parallel_chain = RunnableParallel({
    "summary" : summary_chain,
    "example" : example_chain,
    "quiz" : quiz_chain
})

result = parallel_chain.invoke({
    "topic": "Cricket"
})

print(result["summary"])
print(result["example"])
print(result["quiz"])


#-----------Runnable Passthrough---------------------------------
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableParallel

load_dotenv()


model = ChatGroq(
    model = "llama-3.1-8b-instant", 
    temperature = 0
)

summary_prompt = PromptTemplate.from_template(
    "Write a 20 words summary about {topic}"
)

parser = StrOutputParser()

summary_chain = summary_prompt | model | parser
 
chain = RunnableParallel(
    topic = RunnablePassthrough(),
    summary = summary_chain
)

result = chain.invoke("Cricket")

print("Original Topic:", result["topic"])
print("Generated Summary:", result["summary"])