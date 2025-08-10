from pydantic import BaseModel, EmailStr, Field
from typing import Optional, Literal
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()


model = ChatGoogleGenerativeAI(model = "gemini-2.5-pro")

# class for student
class Student(BaseModel):

    name: str = "Rahim"
    age: Optional[int] = None
    email: EmailStr
    cgpa: float = Field(gt=0, lt=10, default = 6, description = "A decimal value of cgpa between 0 to 10")

# class for Review
class Review(BaseModel):
    key_themes: list[str] = Field(description='write all the key words in a list')
    summary: str = Field(description='A brief summary of the review')
    sentiment: Literal['pos','neg'] = Field(description='Return the sentiment of the review as positive, negative or nutral')
    pros: Optional[list[str]] = Field(description='Write down all the positive sides')
    cons: Optional[list[str]] = Field(description='Write down all the negative sides')
    name: Optional[str] = Field(description='Write the name of the reviewer')

new_stu = {'name': 'rakib', 'age': 27, 'email': 'rakib@gmail.com'}

student = Student(**new_stu)

student_dict = dict(student)

student_json = student.model_dump_json()

#print(student)
#print(student_dict)
#print(student_json)

# For Review result

review = '''
The hardware is great, but the software feels bloated. There are too mary pre_installed apps that I can not  remove. Also, the UI looks outdated compared to other brands. Hoping for the software update will fix this.
'''
structured_model = model.with_structured_output(Review)
result = structured_model.invoke(review)
print(result)