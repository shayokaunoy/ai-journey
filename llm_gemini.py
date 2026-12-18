from google import genai

client = genai.Client()

def ask(question):
    answer = client.models.generate_content(
        model = "gemini-3.5-flash-lite",
        contents = question

    )
    return answer.text

print(ask("what is a GPU? answer in 2 sentences"))
print(ask("what is RAM? answer in 1 sentence"))