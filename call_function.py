from google.genai import types
from functions.get_files_info import schema_get_files_info, get_files_info
from functions.get_files_content import schema_get_file_content, get_file_content
from functions.run_python_file import schema_run_python_file, run_python_file
from functions.write_file import schema_write_file, write_file

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file,
    ],
)


def call_function(function_call, verbose=False):
    """Dispatch a tool function call and wrap the result in a types.Content response."""
    function_name = (getattr(function_call, "name", None) or "")

    if verbose:
        print(f"Calling function: {function_name}({getattr(function_call, 'args', {})})")
    else:
        print(f" - Calling function: {function_name}")

    function_map = {
        "get_files_info": get_files_info,
        "get_file_content": get_file_content,
        "run_python_file": run_python_file,
        "write_file": write_file,
    }

    if function_name not in function_map:
        response = types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )

        if not response.parts:
            raise RuntimeError("call_function returned Content with empty parts")
        if response.parts[0].function_response is None:
            raise RuntimeError("call_function returned Content with empty function_response")
        if response.parts[0].function_response.response is None:
            raise RuntimeError("call_function returned Content with empty function_response.response")

        return response

    args = dict(function_call.args) if getattr(function_call, "args", None) else {}
    args["working_directory"] = "./calculator"

    function_result = function_map[function_name](**args)

    response = types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": function_result},
            )
        ],
    )

    if not response.parts:
        raise RuntimeError("call_function returned Content with empty parts")
    if response.parts[0].function_response is None:
        raise RuntimeError("call_function returned Content with empty function_response")
    if response.parts[0].function_response.response is None:
        raise RuntimeError("call_function returned Content with empty function_response.response")

    return response
