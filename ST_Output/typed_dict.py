from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import streamlit as st
from typing import TypedDict

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-2.5-pro")

# Class #Chema
class Review(TypedDict):

    summary: str
    sentiment: str

structured_model = model.with_structured_output(Review)



result = structured_model.invoke("""The hardware is great, but the software feels bloated. There are too mary pre_installed apps that I can not  remove. Also, the UI looks outdated compared to other brands. Hoping for the software update will fix this.""")

print(result)