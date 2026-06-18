import os
from google.genai import types



schema_write_file = types.FunctionDeclaration(
        name="write_file",
        description="Write something into a file relative to the working directory",
        parameters=types.Schema(
            type=types.Type.OBJECT,
            properties={
                "file_path": types.Schema(
                    type=types.Type.STRING,
                    description="Path to file , relative to the working directory (default is the working directory itself)",
                    ),
                "content": types.Schema(
                    type=types.Type.STRING,
                    description="Content to be writen into a file",
                    ),
                },
            ),
        )



def write_file(working_directory: str, file_path: str, content: str) -> str:
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    try:
        if not valid_target_dir:
            return f'Error: Cannot write "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_dir):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        else:
            find_path = os.path.dirname(target_dir)
            make_path = os.makedirs(find_path, exist_ok=True)
            open_file = open(target_dir, "w")
            write_file = open_file.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f" Error: {e}"


