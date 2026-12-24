import time
from google import genai
from google.genai import errors

client = genai.Client()

def ask(question, model_name):
    for attempt in range(3):
        try:
            answer = client.models.generate_content(
                model = model_name,
                contents = question,
            )
            return answer.text
        except errors.APIError as e:
            print("Error:", e.code)
            if e.code == 503 or e.code == 429:
                print("Waiting 5 seconds....")
                time.sleep(5)
            else:
                return "Stopped. Waiting will not fix this."
    return "Tried 3 times, no answer."
print(ask("Say hello in 3 words.", "gemini-3.5-flash-lite"))
print(ask("Say hello in 3 words.", "gemini-fake-model"))

