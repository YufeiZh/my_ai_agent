import os
import argparse
import sys
from dotenv import load_dotenv
from openai import OpenAI
import json
# from google import genai
# from google.genai import types

from prompts import system_prompt
# from functions.tools_gemini import available_functions
from functions.tools_openai import available_functions
from functions.tools_openai import call_function
from config import WORKING_DIRECTORY, MAX_ITERS


def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get("OPEN_ROUTER_API_KEY")

    if api_key is None:
        raise ValueError("API key not set.")

    # client = genai.Client(api_key=api_key)
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    # messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt}
    ]

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")

    iters = 0
    while True:
        iters += 1
        if iters > MAX_ITERS:
            print(f"Maximum iterations ({MAX_ITERS}) reached. Exiting.")
            sys.exit(1)

        try:
            final_response = generate_content(client, messages, verbose=args.verbose)
            if final_response:
                print("Final Response:")
                print(final_response)
                break
        except Exception as e:
            print(f"Error in generating content: {str(e)}")
    

def generate_content(client, messages, verbose=False):
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        # temperature=0,
        tools=available_functions,
    )

    if not response.usage:
        raise RuntimeError("No usage information found in the response.")

    if verbose:
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")

    message = response.choices[0].message
    messages.append(message)

    if message.tool_calls is None:
        return message.content

    for tool_call in message.tool_calls:
        function_args = json.loads(tool_call.function.arguments or "{}")
        call_response = call_function(tool_call, verbose=verbose)
        if not call_response:
            raise RuntimeError(f"Function call failed: {tool_call.function.name}({function_args})")
        if verbose:
            print(f"Function call result: {call_response}")
        messages.append({
            "role": "tool", 
            "tool_call_id": tool_call.id,
            "content": call_response["content"]
        })

'''
def generate_content(client, messages, verbose=False):
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
    )
    
    if not response.usage_metadata:
        raise RuntimeError("No usage metadata found in the response.")

    if verbose:
        # Token usage details
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    if response.candidates:
        for candidate in response.candidates:
            function_call_content = candidate.content
            messages.append(function_call_content)

    # If there's no function call, return the text response as the final response
    if not response.function_calls:
        return response.text

    function_responses = []

    for fc in response.function_calls:
        call_response = call_function(fc, verbose=verbose)
        if (
            not call_response.parts
            or not call_response.parts[0].function_response
        ):
            raise Exception("empty function call result")
        if verbose:
            print(f"-> {call_response.parts[0].function_response.response}")
        function_responses.append(call_response.parts[0])

    if not function_responses:
        raise Exception("no function responses generated, exiting.")
    
    messages.append(types.Content(role="user", parts=function_responses))
'''



if __name__ == "__main__":
    main()
