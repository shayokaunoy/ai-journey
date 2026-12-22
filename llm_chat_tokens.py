from google import genai

client = genai.Client()
chat = client.chats.create(model="gemini-3.5-flash-lite")

questions = [
    "My favorite game is GTA VI. reply in 1 sentence",
    "Suggest one similer game. reply in 1 sentence",
    "Why is it similar? Reply in 1 sentence",
    "What was my favorite game? reply in 1 sente",
]

for question in questions:
    answer = chat.send_message(question)
    usage = answer.usage_metadata
    print("Question:", question)
    print("Answer:", answer.text)
    print("Sent Tokens:", usage.prompt_token_count)
    print("Answer tokens:", usage.candidates_token_count)
    print()

print("Saved History:")
for message in chat.get_history():
    print(message.role, ":", message.parts[0].text)