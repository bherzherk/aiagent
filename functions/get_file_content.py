import os
from config import MAX_CHARS
from google.genai import types


def get_file_content(working_directory, file_path):
    # ensuring both paths are absolute
    working_directory = os.path.abspath(working_directory)
    resolved_directory = os.path.join(working_directory, file_path)

    # Ensuring file path is whitin working dir
    if not resolved_directory.startswith(working_directory):
        display_path = file_path
        return f'Error: Cannot list "{display_path}" as it is outside the permitted working directory'

    # Check if file path is a file
    if not os.path.isfile(resolved_directory):
        return f'Error: File not found or is not a regular file: "{resolved_directory}"'

    try:
        with open(resolved_directory, "r") as f:
            full_content = f.read()
            if len(full_content) > MAX_CHARS:
                return full_content[:MAX_CHARS] + f'\n[...File "{file_path}" truncated at 10000 characters]'

        return full_content
    except Exception as e:
        return f'Error: {str(e)}'

# Get file content schema
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Read and return the content of a specific file from a given directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The directory of the file to be read.",
            ),
        },
    ),
)
