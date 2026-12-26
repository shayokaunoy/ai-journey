import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

shop_name = os.getenv("SHOP_NAME")
model_name = os.getenv("MODEL_NAME")

print("Shop name:", shop_name)
print("Model name:", model_name)

client = genai.Client()

answer = genai.Client()

answer = client.models.generate_content(
    model = model_name,
    contents = "Write a one sentence welcome message for a game shop called" + shop_name,

)
print("Gemini:", answer.text)