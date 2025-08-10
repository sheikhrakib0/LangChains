from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-2.5-pro", temperature=0.1)
result = model.invoke("Tell me 5 best Website for learning ML.")

print(result.content)

