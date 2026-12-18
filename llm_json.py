import json
from google import genai
from google.genai import types

client = genai.Client()

def ask(question):
    answer = client.models.generate_content(
        model = "gemini-3.5-flash-lite",
        contents = question,
        config =types.GenerateContentConfig(response_mime_type="application/json")
    )
    return answer.text

question = 'Tell me about the game "Assassins Creed Ezio Trilogy". Answer in JSON with keys "name", "rating" (a number out of 10), "release_year" (a number), and "min_age" (a number, like 18).'

reply = ask(question)
print(reply)
data = json.loads(reply)

print("Game:", data["name"])
print("Year:", data["release_year"])
print("Rating:", data["rating"])

if data["min_age"] >= 18:
    print("output: It's for adults")
else:
    print("output: For all age people")

