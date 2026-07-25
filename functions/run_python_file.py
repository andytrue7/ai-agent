
import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Run a Python file in the specified working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The path to the Python file to run"
                },
                "args": {
                    "type": "array",
                    "description": "Optional arguments to pass to the Python file",
                    "items": {
                        "type": "string"
                    }
                }
            },
            "required": ["file_path"]
        }
    }
}

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        abs_working_directory = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(abs_working_directory, file_path))
        if os.path.commonpath([abs_working_directory, abs_file_path]) != abs_working_directory:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(abs_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'

        command = ['python', abs_file_path]
        if args:
            command.extend(args)
        completed_process = subprocess.run(command, check=True, capture_output=True, text=True, timeout=30)
        output_str = ""

        if completed_process.returncode != 0:
            output_str = f"Process exited with code {completed_process.returncode}"
        elif completed_process.stdout == "" and completed_process.stderr == "":
            output_str = "No output produced"
        else:
            output_str = f"STDOUT: {completed_process.stdout}\nSTDERR: {completed_process.stderr}"
        return output_str
    except Exception as e:
        return f"Error: executing Python file: {e}"
