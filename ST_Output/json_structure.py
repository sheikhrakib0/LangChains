from pydantic import BaseModel, EmailStr, Field
from typing import Optional, Literal
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()


model = ChatGoogleGenerativeAI(model = "gemini-2.5-pro")

# Schema for json
json_schema = {
    "title": "review",
    "description": "schema about student",
    "type": "object",
    "properties": {
        "key_themes":{
            "type": "array",
            "items":{
                "type":"string"
            },
            "description": "write all the key words in a list"
        },
        "summary":{
            "type": "string",
            "description": "A brief summary of the review"
        },
        "sentiment":{
            "type": "string",
            "enums":["pos","neg"],
            "description":"Return the sentiment of the review as positive, negative or nutral"
        },
        "pros":{
            "type": ["array", "null"],
            "items":{
                "type": "string"
            },
            "descriptoin": "Write down all the positive sides"
        },
        "cons":{
            "type": ["array", "null"],
            "items":{
                "type": "string"
            },
            "descriptoin": "Write down all the negative sides"
        },
        "name":{
            "type":["string","null"],
            "description": "Write down the name of the reviewer."
        }
    },
    "required": [
        "summary", "sentiment"
    ]
}

review = '''
The hardware is great, but the software feels bloated. There are too mary pre_installed apps that I can not  remove. Also, the UI looks outdated compared to other brands. Hoping for the software update will fix this.
Reviwed by Rakib
'''
structured_model = model.with_structured_output(json_schema)
result = structured_model.invoke(review)
print(result)