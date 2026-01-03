import os
import argparse
from google.genai import types
from dotenv import load_dotenv
from google import genai
from prompts import *
from functions.get_files_info import *
from call_function import *

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("GEMINI_API_KEY not found in environment variables")
    
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    client = genai.Client(api_key=api_key)

    for _ in range(MAX_LOOP_ITERATIONS):
        content = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt,
            ),
        )

        if content.candidates is not None:
            for candidate in content.candidates:
                messages.append(candidate.content)

        if content.usage_metadata is None:
            raise RuntimeError("Usage metadata is None")
        
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {content.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {content.usage_metadata.candidates_token_count}")

        function_results = []
        if content.function_calls is not None:
            for function_call in content.function_calls:
                function_call_result = call_function(function_call)

                if function_call_result.parts is None or len(function_call_result.parts) == 0:
                    raise Exception("Error: function_call_result.parts should not be empty")
                
                if function_call_result.parts[0].function_response is None:
                    raise Exception("Error: function_response should not be None")
                
                if function_call_result.parts[0].function_response.response is None:
                    raise Exception("Error: response should not be None")
                
                function_results.append(function_call_result.parts[0])
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
        else:
            print(content.text)
            return

        messages.append(types.Content(role="user", parts=function_results))

    print(f"Maximum number of iterations ({MAX_LOOP_ITERATIONS}) has been reached. Exiting...")
    exit(1)

if __name__ == "__main__":
    main()
