from dotenv import load_dotenv
import os

load_dotenv()

groq_key = os.getenv("GROQ_API_KEY")

print(f"GROQ_API_KEY: {groq_key}")
from groq import Groq

client = Groq(api_key=groq_key)

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[{"role": "user", "content": "Say hello!"}]
)

print("Groq response:", response.choices[0].message.content)