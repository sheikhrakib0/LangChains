from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv
import requests

load_dotenv()


# Tool creation
@tool
def multiply(a:int, b:int) ->int:
    """It will recieve two numbers and this tool will return the multiplied number"""
    return a*b


# model
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.1)

# binding tools with llm
llm_with_tools = llm.bind_tools([multiply])

simple_message = llm_with_tools.invoke("hi, how are you?")
# print(simple_message)

# now trying something that llm can use the tool
message_with_tool = llm_with_tools.invoke("Can you multiply 5 with 8?")
print(message_with_tool)