from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()

# define model 
llm = HuggingFaceEndpoint(
    repo_id="google/gemma-2-2b-it",
    task="text_generation"
)

model = ChatHuggingFace(llm = llm)

# person class
class Person(BaseModel):

    name: str = Field(description="A person full name.")
    age: int = Field(gt=18, description="Age of the person which is greater than 18 years old")
    place: str = Field(description="Birth place of the person")

parser = PydanticOutputParser(pydantic_object=Person)

template = PromptTemplate(
    template="Generate the name, age and city of a fictional person from {place} /n {format_instruction}",
    input_variables=['place'],
    partial_variables={'format_instruction': parser.get_format_instructions()}
)

promt = template.invoke({"place": "Bangladesh"})

#print(promt)

result = model.invoke(promt)
final_result = parser.parse(result.content)
print("Final Resul:", final_result)

# With chain
chain = template | model | parser

chain_result = chain.invoke({'place': 'China'})

print(chain_result)