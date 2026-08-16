from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import List, Optional
from langchain_core.output_parsers import PydanticOutputParser 
from langchain_mistralai import ChatMistralAI

load_dotenv()

model = ChatMistralAI(model = "mistral-small-2603")

class Movie(BaseModel):
    name: str
    release_year: Optional[int]
    genre: List[str]
    director: str
    cast: Optional[List[str]]
    rating: Optional[float]

parser = PydanticOutputParser(pydantic_object=Movie)

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "Extract movie information from the paragraph {formatted_instructions}"),
        ("human", "{paragraph}")
    ]
)

paragraph = input("Paragraph: ")

final_prompt = prompt.invoke({
    "formatted_instructions": parser.get_format_instructions(),
    "paragraph": paragraph
})

response = model.invoke(final_prompt)

print(response.content)

