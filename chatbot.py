import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()  # reads .env and puts its values into the environment

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise SystemExit("GEMINI_API_KEY not found. Copy .env.example to .env and add your key.")

client = genai.Client(api_key=api_key)
MODEL = "gemini-3.5-flash-lite"  # run list_models.py to see current names
SYSTEM_PROMPT = "You are a helpful study assistant for a college student."


def ask_llm(prompt):
    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT),
        )
        return response.text
    except Exception as e:
        return f"Something went wrong ({type(e).__name__}): {e}"


def main():
    print("Study assistant ready. Type 'quit' to exit.")
    while True:
        try:
            question = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye.")
            break
        if question.lower() == "quit":
            print("Bye.")
            break
        if not question:
            continue
        print("\nBot:", ask_llm(question))
        time.sleep(1)  # stay under free-tier rate limits


if __name__ == "__main__":
    main()
