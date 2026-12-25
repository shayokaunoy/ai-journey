from google import genai
from google.genai import types

client = genai.Client()

class Chatbot:
    def __init__(self, rule):
        my_setting = types.GenerateContentConfig(system_instruction=rule)
        self.chat = client.chats.create(
            model = "gemini-3.5-flash-lite",
            config = my_setting,
        )

    def send(self, message):
        answer = self.chat.send_message(message)
        return answer.text

game_bot = Chatbot("You talk about games. Answer in 1 sentence")
movie_bot = Chatbot("You talk about movies. Answer in 1 sentence")

print("Game:", game_bot.send("My favorite game is Max Payne 3"))
print("Game:", game_bot.send("What is my favorite game?"))
print("Movie:", movie_bot.send("What is my favorite movie"))

