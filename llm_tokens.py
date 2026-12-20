from google import genai
from google.genai import types

client = genai.Client()
model_name = "gemini-3.5-flash-lite"

text = "GTA VI is the most awaited game of the decade"

count = client.models.count_tokens(model=model_name, contents=text)

# print("Words:", len(text.split()))
# print("Tokens:", count.total_tokens)

question = "Explain what a video game engine is in 1 sentence"

answer = client.models.generate_content(model=model_name, contents=question)

print(answer.text)
print("Question tokens:", answer.usage_metadata.prompt_token_count)
print("Answer tokens:", answer.usage_metadata.candidates_token_count)
print("Total tokens:", answer.usage_metadata.total_token_count)

question2 = "Write the first sentence of a horror video game story."

print("--- temperature 0 ---")
for i in range(3):
    answer = client.models.generate_content(
        model=model_name,
        contents=question2,
        config = types.GenerateContentConfig(temperature=0.0),
    )
    print(answer.text)

print("--- temperature 1.8 ---")
for i in range(3):
    answer = client.models.generate_content(
        model = model_name,
        contents=question2,
        config = types.GenerateContentConfig(temperature=1.8),
    )
    print(answer.text)

question3 = "Explain what a video game engine is in 3 sentence"

answer = client.models.generate_content(
    model = model_name,
    contents = question3,
    config = types.GenerateContentConfig(max_output_tokens=20),
)

print(answer.text)
print("Answer tokens:", answer.usage_metadata.candidates_token_count)
print("Stop reason:", answer.candidates[0].finish_reason)
print("Thinking tokens:", answer.usage_metadata.thoughts_token_count)
