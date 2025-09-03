import os
import sys
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    # Ensuring both paths are absolute
    working_directory = os.path.abspath(working_directory)
    resolved_directory = os.path.abspath(os.path.join(working_directory, file_path))

    # Ensuring file path is whitin working dir
    if not resolved_directory.startswith(working_directory):
        display_path = file_path
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    # Check if file path exists, otherwise create
    if not os.path.exists(resolved_directory):
        return f'Error: File "{file_path}" not found.'

    # Check if file path is a python file
    if not file_path.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file.'

    try:
        output = subprocess.run([sys.executable, resolved_directory] + args, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=30)
        if output.stdout:
            return f'STDOUT: \n{output.stdout}'
        if output.stderr:
            return f'STDERR: \n{output.stderr}'
        if output.returncode != 0:
            return f'Process exited with code {output.returncode}'
        if not output:
            return "No output produced."

    except Exception as e:
        return f"Error: executing Python file: {e}"

# Run python file schema
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run a Python file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The directory of the Python file to execute.",
            ),
        },
    ),
)
