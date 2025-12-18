import os

def get_files_info(working_directory, directory="."):
    # directory is the relative path within working_directory
    #  where the LLM is accessing

    if not os.path.isdir(working_directory):
        return f'Error: "{working_directory}" is not a directory'

    try:
        working_abs_path = os.path.abspath(working_directory)
        target_abs_path = os.path.join(working_abs_path, directory)
        target_abs_path = os.path.normpath(target_abs_path)
    except OSError as e:
        return f'Error: {str(e)}'

    if not os.path.isdir(target_abs_path):
        return f'Error: "{directory}" is not a directory'

    try:
        valid_target_dir = os.path.commonpath([working_abs_path, target_abs_path]) == working_abs_path
    except OSError as e:
        return f'Error: {str(e)}'

    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    contents = []

    for content in os.listdir(target_abs_path):
        is_dir = os.path.isdir(os.path.join(target_abs_path, content))

        # Non-precise size for directories
        try:
            size = os.path.getsize(os.path.join(target_abs_path, content))
        except OSError as e:
            return f'Error: {str(e)}'

        contents.append(f"  - {content}: file_size={size} bytes, is_dir={is_dir}")

    return "\n".join(contents)
