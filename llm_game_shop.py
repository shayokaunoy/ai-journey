

from google import genai
from google.genai import types
import time

client = genai.Client()

rule = """you are a game shop assistant.
Our games and prices:
GTA V - 20 dollars
Red Dead Redemption 2 - 30 dollars
Max Payne 3 - 10 dollars
Discount: 2 dollars off the total if the customer buys 2 or more games. No other discounts.
If you are asked about anything not written here, say you will ask the manager.
Only use this list. if a game is not in the list, say we don not have it.
Reply in 1 or 2 sentences."""

chat = client.chats.create(
    model="gemini-3.5-flash-lite", 
    config=types.GenerateContentConfig(system_instruction=rule)
    )
while True:
    message = input("You: ")
    if message == "exit":
        break
    parts = chat.send_message_stream(message)
    print("Shopkeepar: ", end="")
    for part in parts:
        if part.text:
            print(part.text, end="", flush=True)
            time.sleep(1)
    print()

