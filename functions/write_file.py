import os

def write_file(working_directory, file_path, content):
    if not os.path.isdir(working_directory):
        return f'Error: "{working_directory}" is not a directory'

    try:
        working_abs_path = os.path.abspath(working_directory)
        file_abs_path = os.path.join(working_abs_path, file_path)
        file_abs_path = os.path.normpath(file_abs_path)
    except OSError as e:
        return f'Error: {str(e)}'

    try:
        valid_target_dir = os.path.commonpath([working_abs_path, file_abs_path]) == working_abs_path
    except OSError as e:
        return f'Error: {str(e)}'
    
    if not valid_target_dir:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    # Create or overwrite the file with the provided content
    try:
        with open(file_abs_path, "w") as f:
            f.write(content)
    except OSError as e:
        return f'Error: {str(e)}'
    
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'