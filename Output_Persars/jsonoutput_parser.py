from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id = "TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task = "text_generation"
)

model = ChatHuggingFace(llm = llm)
model1 = ChatGoogleGenerativeAI(model="gemini-2.5-pro")
parser = JsonOutputParser()

template = PromptTemplate(
    template="Give me the name, age and city of a fictional person. {format_instruction}",
    input_variables=[],
    partial_variables={'format_instruction': parser.get_format_instructions()}
)

prompt = template.format()

result = model1.invoke(prompt)
final_result = parser.parse(result.content)
print(final_result)
print(type(final_result))