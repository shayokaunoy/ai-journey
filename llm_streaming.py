from google import genai

client = genai.Client()

question = "Write a story about a racing driver in 200 words"

parts = client.models.generate_content_stream(
    model = "gemini-3.5-flash-lite",
    contents = question
)

for part in parts:
    if part.text:
        print(part.text, end="|", flush=True)

print()