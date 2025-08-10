from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()


embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
result = embeddings.embed_query("What's our Q1 revenue?")
print(str(result))

#for bigger doc
documents = [
    "I am Rakib.",
    "I am learning Langchain framework.",
    "I am excited about it."
]

result2 = embeddings.embed_documents(documents)
print(str(result2))