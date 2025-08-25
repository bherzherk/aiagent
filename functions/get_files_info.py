import os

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
        dir_content = [f for f in os.listdir(resolved_directory) if f != "__pycache__"]
    except Exception as e:
        return f'Error: {str(e)}'

    output = ""

    for item in dir_content:
        item_path = os.path.join(resolved_directory, item)
        try:
            size = os.path.getsize(item_path)
            is_dir = os.path.isdir(item_path)
            output += f"- {item}: file_size={size} bytes, is_dir={is_dir}\n"
        except Exception as e:
            return f'Error: {str(e)}'

    return output
