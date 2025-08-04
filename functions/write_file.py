import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes string content to a file at a given filepath, replacing the contents of any file that currently exists.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to file to be written, relative to the working directory. If not provided, raise an error.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content that the written file should contain.",
            )
        }
    )
)

def write_file(working_directory, file_path, content):
    abs_working_dir = os.path.abspath(working_directory)
    full_path = os.path.abspath(os.path.join(working_directory, file_path))

    if not full_path.startswith(abs_working_dir):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    try:
        with open(full_path, "w") as f:
            f.write(content)
    except Exception as e:
        return f"Error:{e}"

    #with open(full_path, "w") as f:
    #    f.write(content)

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'