from google import genai

client = genai.Client()

def ask(question):
    answer = client.models.generate_content(
        model = "gemini-3.5-flash-lite",
        contents = question,
    )
    return answer.text

examples = """Message: I paid but got no coins
label: PAY

Message: My character is stuck in a wall
label: BUG

Message: Please add new beautiful girls
label: IDEA"""

messages = [
    "I was charged twice",
    "The sound stops after 5 minutes",
    "please add babys and more hot women",
    "I cannot jump after the update",
]


for message in messages:
    question = examples + "\n\nMessage: " + message + "\nlabel:"
    print(question)
    print(message, "->", ask(question))