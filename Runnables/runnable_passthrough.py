from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.schema.runnable import RunnableSequence, RunnableParallel, RunnablePassthrough
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.1)

prompt1 = PromptTemplate(
    template="Generate a joke about {topic}",
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template="Explain the joke - {topic}",
    input_variables=['topic']
)

parser = StrOutputParser()

chain_joke = RunnableSequence(prompt1, model, parser)


parellel_chain = RunnableParallel({
    'joke': RunnablePassthrough(),
    'explanation': RunnableSequence(prompt2, model, parser)
})

chain = RunnableSequence(chain_joke, parellel_chain)

result = chain.invoke({"topic": "Football"})

print(result)

