import json
from google import genai
from google.genai import types
import pandas as pd


client = genai.Client()

def ask(question):
    answer = client.models.generate_content(
        model = "gemini-3.5-flash-lite",
        contents = question,
        config = types.GenerateContentConfig(response_mime_type="application/json")
    )
    return answer.text

games = ["Assassins Creed 2", "Red Dead Redemption 2", "Call of Duty"]
results = []

for game in games:
    question = 'Tell me about the game "' + game + '". Answer in JSON with keys "name", "rating" (a number out of 10), "release_year" (a number), and "min_age" (a number like 18).'
    reply = ask(question)
    data = json.loads(reply)
    results.append(data)


table = pd.DataFrame(results)
print(table)

