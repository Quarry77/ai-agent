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
    import os

    working_directory_abs = os.path.abspath(working_directory)
    target_directory_abs = os.path.normpath(os.path.join(working_directory_abs, directory))
    
    # Will be True or False
    valid_target_dir = os.path.commonpath([working_directory_abs, target_directory_abs]) == working_directory_abs
    if not valid_target_dir:
        raise Exception(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
    
    if not os.path.isdir(target_directory_abs):
        raise Exception(f'Error: "{directory}" is not a directory')
    
    directory_contents = os.listdir(target_directory_abs)
    files_info = []

    for item in directory_contents:
        try:
            item_path = os.path.join(target_directory_abs, item)
            item_is_dir = os.path.isdir(item_path)
            item_size = 0
            if not item_is_dir:
                item_size = os.path.getsize(item_path)
        except Exception as error:
            return f"Error: {error.print()}"

        files_info.append(f"{item}: file_size={item_size} bytes, is_dir={item_is_dir}")

    return files_info