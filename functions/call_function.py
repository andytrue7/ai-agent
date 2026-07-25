from collections.abc import Callable
import json

from config import WORKING_DIRECTORY

from .get_files_info import get_files_info, schema_get_files_info
from .get_file_content import get_file_content, schema_get_file_content
from .write_file import schema_write_file, write_file
from .run_python_file import run_python_file, schema_run_python_file

available_functions = [
    schema_get_files_info,
    schema_get_file_content,
    schema_write_file,
    schema_run_python_file,
]

def call_function(tool_call, verbose: bool = False) -> dict:
    function_name = tool_call.function.name
    function_args = json.loads(tool_call.function.arguments or "{}")
    function_args["working_directory"] = WORKING_DIRECTORY
    if verbose:
        print(f" - Calling function: {function_name}({function_args})")
    else:
        print(f" - Calling function: {function_name}")

    function = function_map.get(function_name)
    if not function:
        return {
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": f"Error: Unknown function: {function_name}"
        }
    result = function(**function_args)
    return {
        "role": "tool",
        "tool_call_id": tool_call.id,
        "content": result
    }

function_map: dict[str, Callable[..., str]] = {
    "get_files_info": get_files_info,
    "get_file_content": get_file_content,
    "write_file": write_file,
    "run_python_file": run_python_file,
}
