import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from call_function import available_functions, call_function
from config import MAX_ITERATIONS

def main():

    system_prompt = """
    You are a helpful AI coding agent.

    When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

    - List files and directories
    - Read file contents
    - Execute Python files with optional arguments
    - Write or overwrite files

    All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
    """
    verbose = "--verbose" in sys.argv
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
    for iteration in range(MAX_ITERATIONS):
        try:
            response = client.models.generate_content(
                model='gemini-2.0-flash-001',
                contents=messages,
                config=types.GenerateContentConfig(
                    tools=[available_functions], system_instruction=system_prompt)
            )
            # Add model's response candidates to the conversation
            for candidate in response.candidates:
                messages.append(candidate.content)
            # Final response
            if response.text and not response.function_calls:
                print(f"\n Final response: \n{response.text}")
                break

            # LLM call the function
            #function_responses = []

            for function_call_part in response.function_calls:
                function_call_result = call_function(function_call_part, verbose)

                if (
                    not function_call_result.parts
                    or not function_call_result.parts[0].function_response
                ):
                    raise Exception("empty function call result")

                # user message
                user_message =types.Content(
                    role="user",
                    parts=function_call_result.parts
                )
                messages.append(user_message)
                if verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")

                #function_responses.append(function_call_result.parts[0])
            if not response.text and not response.function_calls:
                print("No Function calls and no final response. Exiting.")
                break

        except Exception as e:
            print(f" Error during iteration {iteration}: {e}")
            break

# calling main
if __name__ == "__main__":
    main()
