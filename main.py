import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types  # Added import for types
from prompts import system_prompt
from call_function import available_functions, call_function

# 1. Load variables from .env
load_dotenv()

# 2. Retrieve and validate the API key
api_key = os.environ.get("GEMINI_API_KEY")

if api_key is None:
    raise RuntimeError(
        "GEMINI_API_KEY not found. Please ensure it is defined in your .env file."
    )

# 3. Create a new instance of the Gemini client
client = genai.Client(api_key=api_key)

# 4. Handle command-line arguments
parser = argparse.ArgumentParser(description="Gemini Chatbot")
parser.add_argument("user_prompt", type=str, help="The prompt to send to the AI")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

# Create a new list of types.Content, setting the user's prompt as the first message
messages = [
    types.Content(
        role="user",
        parts=[types.Part(text=args.user_prompt)]
    )
]

# Run Gemini loop; stop when no tool call is requested or after max iterations.
for iteration in range(20):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt,
        ),
    )

    # Verify usage_metadata exists before accessing properties
    if response.usage_metadata is None:
        raise RuntimeError("API request failed: usage_metadata is missing from the response.")

    if args.verbose:
        print(f"Iteration {iteration + 1}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        print("-" * 32)

    # Add model candidates to history for next round
    if response.candidates:
        for candidate in response.candidates:
            if getattr(candidate, "content", None):
                # candidate.content is a Content object, not an iterable list
                messages.append(candidate.content)

    # Process any function calls
    function_results = []
    if response.function_calls:
        for function_call in response.function_calls:
            function_call_result = call_function(function_call, verbose=args.verbose)
            function_results.append(function_call_result.parts[0])
            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")

        # Add tool results so the model can continue reasoning
        messages.append(types.Content(role="user", parts=function_results))
        continue

    # No function call request means the model gave a final answer
    print("Response:")
    print(response.text)
    break

else:
    # Loop exhausted
    print("Error: reached maximum iteration limit (20) without a final model response.")
    import sys

    sys.exit(1)
