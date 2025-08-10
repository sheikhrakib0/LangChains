from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id = "TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task = "text_generation"
)

model1 = ChatHuggingFace(llm = llm)
model = ChatGoogleGenerativeAI(model="gemini-2.5-pro")

# 1st prompt
template1 = PromptTemplate(
  template="Write a detailed report on {topic}",
  input_variables={'topic'}
 )

# 2nd prompt
template2 = PromptTemplate(
  template="Write a 5 line summary on the following text. /n{text}",
  input_variables={'text'}
 )


prompt1 = template1.invoke({'topic': 'black hole'})
result = model.invoke(prompt1)

prompt2 = template2.invoke({'text':result.content})
#final_result = model.invoke(prompt2)

#print(final_result)

# Now using StrOutputParser
parser = StrOutputParser()

# Chain
chain = template1 | model | parser | template2 | model1 | parser

result_str = chain.invoke({'topic': 'stars'})
print(result_str)