import os

from config import MAX_CHARS
from .get_files_info import get_files_info

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        if not get_files_info(working_directory, file_path):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(os.path.join(working_directory, file_path)):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        content = ""
        with open(os.path.join(working_directory, file_path), 'r') as f:
            content = f.read(MAX_CHARS)
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return content
    except Exception as e:
        return f'Error: {str(e)}'
