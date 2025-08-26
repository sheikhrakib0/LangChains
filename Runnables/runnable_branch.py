from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.schema.runnable import RunnableSequence, RunnableParallel, RunnablePassthrough, RunnableLambda, RunnableBranch
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.1)

prompt1 = PromptTemplate(
    template="Write a detialed report on {topic}",
    input_variables=['topic']
)
prompt2 = PromptTemplate(
  template="Summarize the following text - {topic}",
  input_variables=['topic']
 )


parser = StrOutputParser()

chain_report = RunnableSequence(prompt1, model, parser)


branch_chain = RunnableBranch(
    (lambda x: len(x.split())>300, RunnableSequence(prompt2, model, parser)),
    RunnablePassthrough()
)

chain = RunnableSequence(chain_report, branch_chain)

result = chain.invoke({"topic": "Football"})

print(result)

