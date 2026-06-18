import os
import argparse
from google.genai import types
from dotenv import load_dotenv
from google import genai
from prompts import system_prompt
from call_function import available_functions
from call_function import call_function

def main():

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("API key missing")

    client = genai.Client(api_key=api_key)
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    
    messages: list[types.Content] = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    response = client.models.generate_content(model='gemini-2.5-flash', contents=messages, config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt),)
    metadata = response.usage_metadata
    if metadata is None:
        raise RuntimeError("Failed API request")
    prompt_token_count = metadata.prompt_token_count
    candidates_token_count = metadata.candidates_token_count
    for function_call in response.function_calls:
        function_call_result = call_function(function_call, args.verbose)
    if function_call_result.parts is None:
        raise Exception (" Error:")

    if function_call_result.parts[0].function_response is None:
        raise Exception (" Error:")

    if function_call_result.parts[0].function_response.response is None:
        raise Exception (" Error:")


    if args.verbose == True:
        print(f"-> {function_call_result.parts[0].function_response.response}")

    print("Response:")

    if response.function_calls is not None:
        for function_call in response.function_calls:
            print(f"Calling function: {function_call.name}({function_call.args})")

    else:
        print(response.text)
    


if __name__ == "__main__":
    main()
