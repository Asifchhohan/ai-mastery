import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    max_retries=3,
)

MODELS = ["gemini-flash-latest", "gemini-4-hydrogen"]

def ask(prompt):
    for model in MODELS:
        try:
            response = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"[{model} nahi chala: {e.__class__.__name__}, agla try kar raha hoon...]")
    return "Koi bhi model nahi chala. Thori der baad try karo."

bura_prompt = "Mere business ke liye post likho."

acha_prompt = """Tum ek social media marketing expert ho.
Task: Mere business ke liye ek Facebook post likho.
Context: Lahore mein meri chhoti si bakery hai, naam 'Asif Bakers'. Is hafte naya chocolate cake launch ho raha hai, price Rs 1200.
Format: Roman Urdu, 3-4 lines, 2 emojis, aakhir mein call-to-action.
Constraints: 60 words se kam. Koi jhoota daawa mat karna."""

print("========== BURA PROMPT ==========")
print(ask(bura_prompt))
print("\n========== ACHA PROMPT ==========")
print(ask(acha_prompt))