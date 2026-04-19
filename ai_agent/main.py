import os
from dotenv import load_dotenv

from google import genai
from google.genai import types

import argparse

from prompts import system_prompt

from call_function import available_functions, call_function

def main():
    
    #load the environment variables from .env and check API key exists
    load_dotenv()

    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key is None:
        raise RuntimeError("You dont have an API key!")

    #use the API key to create a new instance of a Gemini client
    client = genai.Client(api_key=api_key)

    #establish argparse
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    # Now we can access `args.user_prompt`  
   
    #Create a new list of types.Content, and set the user's prompt as the only message (for now):
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    
    #Model-calling logic; prompt and response method
    for _ in range(20):
        # call the model, handle responses, etc.
        response = client.models.generate_content(
            model='gemini-2.5-flash', 
            contents=messages,
            config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt
            )     
        )
        function_responses = []
        for i in response.candidates:
            messages.append(i.content)


    


        #print the number of tokens consumed by the interaction
        if response.usage_metadata is None:
            raise RuntimeError("Response has no usage_metadata")
        X = response.usage_metadata.prompt_token_count
        Y = response.usage_metadata.candidates_token_count 

        #check for verbose
    
        if args.verbose is True:
            print(f'User prompt: {args.user_prompt}')
            print(f'Prompt tokens: {X}')
            print(f'Response tokens: {Y}')
            
        if response.function_calls is not None:
            for i in response.function_calls:
                print(f" - Calling function: {i.name}")
                result = call_function(i, verbose=args.verbose)
                if result.parts is None:
                    raise Exception("Results does not exist")
                elif result.parts[0].function_response is None:
                    raise Exception("Results does not exist")
                elif result.parts[0].function_response.response is None:
                    raise Exception("Results does not exist")
                function_responses.append(result.parts[0])
                if args.verbose:
                    print(f"-> {result.parts[0].function_response.response}")
            messages.append(types.Content(role="user", parts=function_responses))

                
                
        else:
            print(f'Response: {response.text}')
            return
        # print("Hello from ai-agent!")
    print("Agent reached maximum iterations without finishing.")
    exit(1)


if __name__ == "__main__":
    main()
