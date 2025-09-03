import os
from google.genai import types

def write_file(working_directory, file_path, content):
    # ensuring both paths are absolute
    working_directory = os.path.abspath(working_directory)
    resolved_directory = os.path.join(working_directory, file_path)

    # Ensuring file path is whitin working dir
    if not resolved_directory.startswith(working_directory):
        display_path = file_path
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    # Check if file path exists, otherwise create
    parent_dir = os.path.dirname(resolved_directory)
    if not os.path.exists(parent_dir):
        os.makedirs(parent_dir, exist_ok=True)

    # Writing the file
    try:
        with open(resolved_directory, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: {str(e)}'

# Write file schema
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write a content for a specific file from a given directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The directory of the file to be written.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write into the file.",
            )
        },
    ),
)
