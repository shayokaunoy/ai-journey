from google import genai
from google.genai import types
from pydantic import BaseModel, Field
import pandas as pd

class Game(BaseModel):
    name: str
    rating: float | None = Field(description="Rating out of 10, like 7.5. null if unknown")
    release_year: int | None = Field(description="null if the game was never released")
    min_age: int | None = Field(description="null if unknown")

client = genai.Client()

def ask(question):
    answer = client.models.generate_content(
        model = "gemini-3.5-flash-lite",
        contents = question,
        config = types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=Game,
        ),
    )
    return answer

games = ["GRIS", "Max Payne", "Bully 2"]
result = []

for game in games:
    question = 'Tell me about the game "' + game + '".'
    answer = ask(question)
    info = answer.parsed
    result.append(info.model_dump())

table = pd.DataFrame(result)
table["release_year"] = table["release_year"].astype("Int64")
print(table)
