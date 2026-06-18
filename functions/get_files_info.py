from google.genai import types
import os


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


def get_files_info(working_directory: str, directory: str = ".") -> str:
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    try:
        
        if valid_target_dir == False:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if os.path.isdir(target_dir) == False:
            return f'Error: "{directory}" is not a directory'
        else:
            dir_list = os.listdir(target_dir)
            file_list = []
            for item in dir_list:
                item_path = os.path.join(target_dir, item)
                file_size = os.path.getsize(item_path)
                is_dir = os.path.isdir(item_path)
                i = (f"- {item}: file_size={file_size} bytes, is_dir={is_dir}")
                file_list.append(i)

        formated_list = "\n".join([f"{info}" for info in file_list])
        return formated_list
    except Exception as e:
        return f"Error: {e}"

