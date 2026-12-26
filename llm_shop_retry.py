import time
from google import genai
from google.genai import types
from google.genai import errors

client = genai.Client()

class ShopBot:
    def __init__(self, rule):
        my_setting = types.GenerateContentConfig(system_instruction=rule)
        self.chat = client.chats.create(
            model = "gemini-3.5-flash-lite",
            config = my_setting,
        )
    def send(self, message):
        for attempt in range(3):
            try:
                answer = self.chat.send_message(message)
                return answer.text
            except errors.APIError as e:
                print("Error:", e.code)
                if e.code == 503 or e.code == 429 or e.code == 404:
                    print("waiting 5 seconds.....")
                    time.sleep(5)
                else:
                    return "Something is wrong with the bot."
        return "Server is busy, please try again later."
    def start(self):
        while True:
            message = input("You:")
            if message == "exit":
                break
            answer = self.send(message)
            print("shop:", answer)

rule = """you are a game shop assistant.
Our games and prices:
GTA V - 20 dollars
Red Dead Redemption 2 - 30 dollars
Max Payne 3 - 10 dollars
Discount: 2 dollars off the total if the customer buys 2 or more games. No other discounts.
If you are asked about anything not written here, say you will ask the manager.
Only use this list. if a game is not in the list, say we don not have it.
Reply in 1 or 2 sentences."""

shop = ShopBot(rule)
shop.start()
