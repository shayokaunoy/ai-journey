from google import genai
client = genai.Client()

def ask(question):
    answer = client.models.generate_content(
        model = "gemini-3.5-flash-lite",
        contents = question,
    )
    return answer.text

problem = """I buy 3 games. Each game costs 60 dollars.
First I get a 25 percent discount on the total.
Then i use a 10 dollar cupon
then 10 percent tax is added
what is the final price?"""

fast = problem + "\n\nReply with only the final number."
steps = problem + "\n\nSolve it step by step, one line per step. write the final price on the last line."
symbols = problem + """
Sovle it step by step.
Write each step only as an equation, one per line, no words.
Use plain text, no LaTex.
Example of the style: 5 X 20 = 100
on the last line write: Final = the price"""

print("FAST:", ask(fast))
print("_ _ _ _ _")
print("STEPS:", ask(steps))
print("SYMBOLS:", ask(symbols))