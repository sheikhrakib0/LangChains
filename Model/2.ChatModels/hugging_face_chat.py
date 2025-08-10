from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from huggingface_hub import login
login() 

load_dotenv()

LLM = HuggingFaceEndpoint(
    repo_id="google/flan-t5-base",
    task="text2text-generation"
)

model = ChatHuggingFace(llm=LLM)

message = [
    ("system", "You're a helpful assitant,answer the question"),
    ("human", "What is the capital city of Bangladesh?")
]
result = model.invoke("What is the capital of Bangladesh?")

print(result.content)

# Token Problem