import os
from google.genai import types



schema_get_file_content = types.FunctionDeclaration(
        name="get_file_content",
        description="Lists the content of file in a specified directory relative to the working directory",
        parameters=types.Schema(
            type=types.Type.OBJECT,
            required=["file_path"],
            properties={
                "file_path": types.Schema(
                    type=types.Type.STRING,
                    description="Path to a file, relative to the working directory (default is the working directory itself)",
                    ),
                },
            ),
        )






def get_file_content(working_directory: str, file_path: str) -> str:
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    try:
        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_dir):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        else:
            open_file = open(target_dir)
            read_file = open_file.read(10000)
            if open_file.read(1):
                read_file += f'[...File "{file_path}" truncated at 10 000 characters]'

        return read_file
    except Exception as e:
        return f" Error: {e}"

