from google import genai
from google.genai import errors

client = genai.Client()

try:
    answer = client.models.generate_content(
        model = "gemini-fake-model",
        contents = "Hello",
    )
    print(answer.text)
except errors.APIError as e:
    print("Error Number:", e.code)
    print("Reason:", e.message)

print("The program is still running")

