from langchain_groq import ChatGroq
from dotenv import load_dotenv
from typing import TypedDict, Annotated
load_dotenv()

model = ChatGroq(
    model_name="openai/gpt-oss-20b",
    temperature=0
)

class Review(TypedDict):
    key_theme: Annotated[str,"Main theme of the review"]
    Summary: Annotated[str, "Brief summary of the review"]
    pros: Annotated[str, "Positive aspects"]
    cons: Annotated[str, "Negative aspects"]

structured_model = model.with_structured_output(Review)

result = structured_model.invoke("""A laptop is a portable personal computer.
It is useful for studying, working and gaming.
It is easy to carry and has a rechargeable battery.
However, laptops can be expensive and require careful handling.""")



print(result)