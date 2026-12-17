from dotenv import load_dotenv
from openai import OpenAI
import os

found = load_dotenv()
print("Loaded .env:", found)
client = OpenAI(
    api_key=os.getenv("GOOGLE_STUDIO_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

# Initialize conversation history with a system prompt
messages = [
    {"role": "system", "content": "You are a helpful senior Python engineer. Keep answers brief and practical."}
]

total_session_tokens = 0
temp = .3
print("Chatbot started! Type 'exit' to quit.\n")

while True:

    user_input = input("You: ").strip()
    if user_input.lower() in ["exit", "quit"]:
        print(f"\nSession ended. Total tokens used: {total_session_tokens}")
        break
    if not user_input:
        continue
    # TODO 1: Append the user's message dictionary to the `messages` list
    new_message = {"role": "user", "content": user_input}
    messages.append(new_message)

    # TODO 2: Call client.chat.completions.create() passing the full `messages` list
    # Use model="gpt-4o-mini" and temperature=0.3
    response = client.chat.completions.create(
                model="models/gemini-3.8-flash",
                temperature=temp,
                messages = messages
            )
    # TODO 3: Extract the assistant's text reply and print it
    reply = response.choices[0].message.content
    usage = response.usage

    # TODO 4: Append the assistant's reply dictionary back into `messages` 
    # so the model remembers it on the next loop iteration
    messages.append({"role": "assistant", "content": reply})
    # TODO 5: Update `total_session_tokens` using response.usage.total_tokens 
    # and print the current turn's prompt vs. completion token count
    total_session_tokens = response.usage.total_tokens