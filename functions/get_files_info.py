import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    # Ensuring both paths are absolute
    working_directory = os.path.abspath(working_directory)
    resolved_directory = os.path.abspath(os.path.join(working_directory, directory))

    # Check if relative dir is a directory
    if not os.path.isdir(resolved_directory):
        return f'Error: "{resolved_directory}" is not a directory'

    # Ensuring relative dir is whitin working dir
    if not resolved_directory.startswith(working_directory):
        display_path = directory
        return f'Error: Cannot list "{display_path}" as it is outside the permitted working directory'

    try:
        files_info = []
        for filename in os.listdir(resolved_directory):
            filepath = os.path.join(resolved_directory, filename)
            file_size = 0
            is_dir = os.path.isdir(filepath)
            file_size = os.path.getsize(filepath)
            files_info.append(
                f"- {filename}: file_size={file_size} bytes, is_dir={is_dir}"
            )
        return "\n".join(files_info)
    except Exception as e:
        return f"Error listing files: {e}"

# Get files info schema
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)
