import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_files_info(working_directory, directory="."):
    """
    Retrieves information about files in a specified directory, 
    ensuring the target directory remains within the permitted working directory.
    """
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    
    # Enforce boundary
    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    # Enforce directory type
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'
    
    try:
        items_info = []
        
        # Iterate over the contents of the target directory
        for item in os.listdir(target_dir):
            item_path = os.path.join(target_dir, item)
            
            # Gather metadata
            file_size = os.path.getsize(item_path)
            is_dir = os.path.isdir(item_path)
            
            # Format and append
            items_info.append(f"- {item}: file_size={file_size} bytes, is_dir={is_dir}")
        
        # Handle empty directories gracefully for the LLM
        if not items_info:
            return f"The directory '{directory}' is empty."
            
        return "\n".join(items_info)
        
    except Exception as e:
        # Catch any OS-level errors (e.g., permission denied) and return as a string
        return f'Error: Failed to read directory contents. Details: {str(e)}'