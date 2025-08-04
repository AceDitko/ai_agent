import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python import schema_run_python_file
from functions.write_file import schema_write_file
from functions.call_function import call_function
import sys


verbose_flag = False

if len(sys.argv) < 2:
    print("Program requires a text string")
    exit(1)
else:
    user_prompt = sys.argv[1]

if "--verbose" in sys.argv:
    verbose_flag = True

system_prompt = system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

messages = [
    types.Content(role="user", parts=[types.Part(text=user_prompt)]),
]

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file
    ]
)

for i in range(20):
    try:
        content = client.models.generate_content(
            model="gemini-2.0-flash-001",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt
            )
        )

        for candidate in content.candidates:
            messages.append(candidate.content)

        if content.function_calls:
            #print(f"Calling function: {content.function_calls[0].name}({content.function_calls[0].args})")
            #print(content.function_calls)
            function_call_result = call_function(content.function_calls[0], verbose_flag)
            if not function_call_result.parts[0].function_response.response:
                raise Exception("Error: shit's fucked")
                    #return f"Error: shit's fucked"
            else:
                messages.append(
                    types.Content(
                        role="tool",
                        parts=[
                                types.Part(function_response=function_call_result.parts[0].function_response)   
                        ]
                    )
                )
                if verbose_flag:
                    print(f"-> {function_call_result.parts[0].function_response.response['result']}")
            continue
        #else:
        #    print(content.text)

        if content.text:
            print(content.text)
            break

    except Exception as e:
        # uh oh we got an error
        print(e)
        break

if verbose_flag:
            print(f"User prompt: {user_prompt}")
            print(f"Prompt tokens: {content.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {content.usage_metadata.candidates_token_count}")