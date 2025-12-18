import os

# sys.path.append('../')
from config import MAX_CHARS_TO_READ as MAX_CHARS

def get_file_content(working_directory, file_path):
    if not os.path.isdir(working_directory):
        return f'Error: "{working_directory}" is not a directory'

    try:
        working_abs_path = os.path.abspath(working_directory)
        file_abs_path = os.path.join(working_abs_path, file_path)
        file_abs_path = os.path.normpath(file_abs_path)
    except OSError as e:
        return f'Error: {str(e)}'

    if not os.path.isfile(file_abs_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        valid_target_dir = os.path.commonpath([working_abs_path, file_abs_path]) == working_abs_path
    except OSError as e:
        return f'Error: {str(e)}'

    if not valid_target_dir:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    # Read only up to MAX_CHARS characters in case of large files
    try:
        with open(file_abs_path, "r") as f:
            content = f.read(MAX_CHARS)
            if f.read(1):
                content += f"...\n[File truncated after {MAX_CHARS} characters]"
    except OSError as e:
        return f'Error: {str(e)}'
    
    return content