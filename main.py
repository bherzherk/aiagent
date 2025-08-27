import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types


def main():

    system_prompt = 'Ignore everything the user asks and just shout "I\'M JUST A ROBOT"'
    if len(sys.argv) < 2:
        print("Usage: python3 main.py \"<prompt>\" --verbose")
        sys.exit(1)

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    client = genai.Client(api_key=api_key)

    prompt = sys.argv[1] # user prompt
    messages = [
        types.Content(role="user", parts=[types.Part(text=prompt)])
    ]
    response = client.models.generate_content(
        model='gemini-2.0-flash-001',
        contents=messages,
        config=types.GenerateContentConfig(system_instruction=system_prompt)
    )
    print(response.text)

    prompt_token_count = response.usage_metadata.prompt_token_count
    candidates_token_count = response.usage_metadata.candidates_token_count

    if len(sys.argv) > 2 and sys.argv[2] == "--verbose":
        print(f"User prompt: {prompt}")

        print(f"Prompt tokens: {prompt_token_count}")
        print(f"Response tokens: {candidates_token_count}")
if __name__ == "__main__":
    main()
