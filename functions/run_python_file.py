import os
import subprocess
from config import EXECUTE_TIMEOUT_SECONDS

def run_python_file(working_directory, file_path, args=[]):
    if not os.path.isdir(working_directory):
        return f'Error: "{working_directory}" is not a directory'

    try:
        working_abs_path = os.path.abspath(working_directory)
        file_abs_path = os.path.join(working_abs_path, file_path)
        file_abs_path = os.path.normpath(file_abs_path)
    except OSError as e:
        return f'Error: {str(e)}'

    if not os.path.isfile(file_abs_path):
        return f'Error: File "{file_path}" does not exist'

    try:
        valid_target_dir = os.path.commonpath([working_abs_path, file_abs_path]) == working_abs_path
    except OSError as e:
        return f'Error: {str(e)}'

    if not valid_target_dir:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    # Check if the file is a Python file
    if not file_abs_path.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file.'
    
    # Run the Python file with arguments
    try:
        result = subprocess.run(
            ['python3', file_abs_path] + args,
            cwd=working_abs_path,
            capture_output=True,
            text=True,
            timeout=EXECUTE_TIMEOUT_SECONDS
        )
        output = []

        if result.stdout:
            output.append(f"STDOUT:\n{result.stdout.strip()}")
        if result.stderr:
            output.append(f"STDERR:\n{result.stderr.strip()}")
        if result.returncode != 0:
            output.append(f"Process exited with code {result.returncode}")

    except subprocess.TimeoutExpired:
        return f'Error: Execution of "{file_path}" timed out after {EXECUTE_TIMEOUT_SECONDS} seconds.'
    except Exception as e:
        return f"Error: executing Python file: {e}"

    return "\n".join(output) if output else "No output produced."