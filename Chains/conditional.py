from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel,Field
from langchain_core.output_parsers  import StrOutputParser
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.runnables import RunnableParallel,RunnableBranch,RunnableLambda
from typing import Literal
load_dotenv()

Model =ChatGroq(model_name="openai/gpt-oss-20b", temperature=0)

parser=StrOutputParser()


class feedback(BaseModel):
    sentiment: Literal["positive", "negative"] = Field(..., description="The sentiment of the feedback, either positive or negative.")

parser2=PydanticOutputParser(pydantic_object=feedback)

prompt1=PromptTemplate(
    template="give a feedback on the following text and classify it as positive or negative \n {feedback}\n {format_instructions}",
    input_variables=["feedback"],
    partial_variables={"format_instructions": parser2.get_format_instructions()}
)

classification_chain=prompt1 | Model | parser2

prompt2=PromptTemplate(
    
    template="give a feedback on the following text and classify it as positive  \n {feedback}",
    input_variables=["feedback"],
  
)
prompt3=PromptTemplate(
    template="give a feedback on the following text and classify it as negative  \n {feedback}",
    input_variables=["feedback"],
    
)

branch_chain1=RunnableBranch(
    (lambda x:x["sentiment"].sentiment=="positive",prompt2 | Model | parser),
    (lambda x:x["sentiment"].sentiment=="negative",prompt3 | Model | parser),
    RunnableLambda(lambda x:"could not find sentiment")
)


chain=  chain = RunnableParallel(
    sentiment=classification_chain,
    feedback=RunnableLambda(lambda x: x["feedback"]),
) | branch_chain1

result=chain.invoke({"feedback":"I love this product! It has exceeded my expectations and I would highly recommend it to anyone looking for quality and reliability."})

print(result)
chain.get_graph().print_ascii()

