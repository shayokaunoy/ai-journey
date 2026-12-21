from google import genai

client = genai.Client()

# def ask(question):
#     answer = client.models.generate_content(
#         model = "gemini-3.5-flash-lite",
#         contents= question,
#     )
#     return answer.text

# # next part where chat can continue:

# print(ask("My favorite game is Red Dead Redemption 2. Remember it"))
# print(ask("what is my favorite game?"))

print("----- chat version -----")

chat = client.chats.create(model="gemini-3.5-flash-lite")

reply = chat.send_message("My favorite game is Red dead Redemption 2. Remember it")
print(reply.text)

reply = chat.send_message("What is my favorite game?")
print(reply.text)

while True:
    message = input("you: ")
    if message == "exit":
        break
    reply = chat.send_message(message)
    print("Gemini:", reply.text)