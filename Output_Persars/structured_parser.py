from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.output_parsers import StructuredOutputParser, ResponseSchema
from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace


load_dotenv()

# LLM model
llm = HuggingFaceEndpoint(
    repo_id="google/gemma-2-2b-it",
    task="text_generation"
)

model = ChatHuggingFace(llm=llm)

schema = [
    ResponseSchema(name="fact_1", description="Fact 1 about the topic"),
    ResponseSchema(name="fact_1", description="Fact 1 about the topic"),
    ResponseSchema(name="fact_1", description="Fact 1 about the topic")
]

parser = StructuredOutputParser.from_response_schemas(schema)

template = PromptTemplate(
    template="Give 3 fact about {topic} \n {format_instruction}",
    input_variables=["topic"],
    partial_variables={"format_instruction": parser.get_format_instructions()}
)

prompt = template.invoke({'topic': 'black hole'})

result = model.invoke(prompt)
final_result = parser.parse(result.content)
print(final_result)
print(result.content)

# Or with chain

chain = template | model | parser

chain_result = chain.invoke({'topic': 'black hole'})
print(chain_result)
