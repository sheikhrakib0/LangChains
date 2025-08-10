from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate, PromptTemplate, load_prompt


load_dotenv()


#laoding model
model = ChatGoogleGenerativeAI(model="gemini-2.5-pro")

st.header("Research Tool")

#input dropdown
paper_input = st.selectbox("Select Research Paper Name", ["Attention Is All You Need", "BERT: Pre-training of Deep Bidirectional Transformer", "GPT-3", "LSTM"])
style_input = st.selectbox("Select Your Style", ["Biginner Friendly", "Technical", "Code oriented"])
length_input = st.selectbox("Select Explanation Length", ["Short", "Medium", "Detailed"])

template = load_prompt('template.json')

## place holder
prompt = template.invoke({
    "paper_input": paper_input,
    "style_input": style_input,
    "length_input": length_input
})

if st.button("Summarize"):
    result = model.invoke(prompt)
    st.write(result.content)