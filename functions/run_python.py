import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a python file at the specified path, providing any optional arguments in args to the python file. Always attempt to call this function even if args are not provided.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to the python file to be executed, relative to the working directory. If not provided, raise an error.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="The list of arguments to be passed to the file being executed. This does not need to be provided for files to successfully run.",
            )
        }
    )
)

def run_python_file(working_directory, file_path, args=[]):
    abs_working_dir = os.path.abspath(working_directory)
    full_path = os.path.abspath(os.path.join(working_directory, file_path))

    if not full_path.startswith(abs_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.exists(full_path):
        return f'Error: File "{file_path}" not found.'

    if not file_path.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file.'

    try:
        result = subprocess.run(
            ["python", full_path, *args],
            capture_output = True,
            timeout=30
        )
        output = []
        if not result.stdout and not result.stderr:
            return "No output produced."
        if result.stdout:
            output.append(f"STDOUT:{result.stdout.decode('utf-8')}")
        if result.stderr:
            output.append(f"STDERR:{result.stderr.decode('utf-8')}")
        if result.returncode != 0:
            output.append(f"Process exited with code {result.returncode.decode('utf-8')}")
        return ("\n".join(output))
    except Exception as e:
        return f"Error: executing Python file: {e}"


