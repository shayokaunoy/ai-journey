from google import genai

client = genai.Client()

def ask(question):
    answer = client.models.generate_content(
        model = "gemini-3.5-flash-lite",
        contents = question
    )
    return answer.text
zero = "Give a label to this message: The game crashes when I open the map"

few = """Message: I paid but got no coins
label: PAY

Message: My character is stuck in a wall
label: BUG

Message: Please add a night mode
label: IDEA

Message: The game chrashes when i open the map
label:

Message: Please add more cars and guns
label:"""

print("ZERO:", ask(zero))
print("_ _ _ _ _")
print("FEW:", ask(few))