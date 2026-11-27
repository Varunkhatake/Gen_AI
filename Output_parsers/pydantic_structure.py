## mainly for data validation and parsing, pydantic is used to define the structure of the data that is expected to be received or sent. It helps in ensuring that the data adheres to the defined schema and provides automatic validation and error handling.

from pydantic import BaseModel, Field, EmailStr
from typing import  Optional
"""class Student(BaseModel):
    name: str 
    age: Optional[int] = None
    grade: int = Field(..., ge=0, le=100, description="Grade must be between 0 and 100")
    email: Optional[EmailStr] = None
new_student = Student(name="John Doe", age=20, grade=85)

print(new_student) ## can convert into dic and json
"""

from langchain_groq import ChatGroq
from dotenv import load_dotenv
from typing import TypedDict, Annotated
load_dotenv()

model = ChatGroq(
    model_name="openai/gpt-oss-20b",
    temperature=0
)

class Review(BaseModel):
    key_theme:str = Field(description="Main theme of the review")
    Summary:str = Field(description="Brief summary of the review")
    pros: str= Field(description="Positive aspects")
    cons: str= Field(description="Negative aspects")

structured_model = model.with_structured_output(Review)

result = structured_model.invoke("""A laptop is a portable personal computer.
It is useful for studying, working and gaming.
It is easy to carry and has a rechargeable battery.
However, laptops can be expensive and require careful handling.""")



print(result)




