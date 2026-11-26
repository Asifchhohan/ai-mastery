import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

response = client.chat.completions.create(
    model="gemini-4-hydrogen",
    messages=[
        {"role": "system", "content": "Tum ek helpful teacher ho jo Roman Urdu mein jawab deta hai."},
        {"role": "user", "content": "LLM kya hota hai? 3 lines mein batao."},
    ],
)

print(response.choices[0].message.content)