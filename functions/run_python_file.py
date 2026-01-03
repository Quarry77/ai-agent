import os
import subprocess
from config import *
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the python file specified by the file_path. Includes any optional args that were included in the command",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the python file that will be run, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="A list containing any arguments to be added to the python file command. The default is None for no arguments",
                items=types.Schema(type=types.Type.STRING),
            ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=None):
    try:
        working_directory_abs = os.path.abspath(working_directory)
        file_path_abs = os.path.abspath(os.path.join(working_directory_abs, file_path))

        if not os.path.commonpath([working_directory_abs, file_path_abs]) == working_directory_abs:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(file_path_abs):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if len(file_path) < 3 or file_path[-3:] != ".py":
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", file_path_abs]
        if args is not None:
            command.extend(args)

        completed_process = subprocess.run(command, cwd=working_directory_abs, capture_output=True, text=True, timeout=MAX_EXECUTION_TIME)

        return_string = ""
        if completed_process.returncode != 0:
            return_string += f'Process exited with code {completed_process.returncode}\n'
        
        if completed_process.stdout == "" and completed_process.stderr == "":
            return_string += 'No output produced\n'
        if completed_process.stdout != "":
            return_string += f'STDOUT:\n{completed_process.stdout}'
        if completed_process.stderr != "":
            return_string += f'STDERR:\n{completed_process.stderr}'

        return return_string
        
    except Exception as error:
        return f"Error: executing Python file: {error}"