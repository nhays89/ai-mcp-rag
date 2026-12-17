import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    api_key=os.getenv("GOOGLE_STUDIO_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)
for m in client.models.list():
    print(m.id)

prompt = "Give me a 1-sentence pitch for a developer tool that debugs SQL queries."

for temp in [0.0, 1.2]:
    print(f"\n--- Temperature: {temp} ---")
    for run in range(2):
        response = client.chat.completions.create(
            model="models/gemini-3.8-flash",
            temperature=temp,
            messages=[
                {"role": "system", "content": "You are a concise startup advisor."},
                {"role": "user", "content": prompt}
            ]
        )
        reply = response.choices[0].message.content
        usage = response.usage
        print(f"Run {run + 1}: {reply}")
        print(f"Tokens -> Prompt: {usage.prompt_tokens}, Completion: {usage.completion_tokens}, Total: {usage.total_tokens}")
