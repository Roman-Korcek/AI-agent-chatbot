import os
import subprocess
from google.genai import types


schema_run_python_file = types.FunctionDeclaration(
        name="run_python_file",
        description="Executes a file in a specified directory relative to the working directory",
        parameters=types.Schema(
            type=types.Type.OBJECT,
            properties={
                "file_path": types.Schema(
                    type=types.Type.STRING,
                    description="Path to a file , relative to the working directory (default is the working directory itself)",
                    ),
                "args": types.Schema(
                    type=types.Type.ARRAY,
                    items=types.Schema(type=types.Type.STRING),
                    description="Argument provided by the user",
                    ),
                },
            ),
        )


def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    try:
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        else:
            command = ["python", target_dir]
            if args is not None:
                command.extend(args)
            result = subprocess.run(command, cwd=working_directory, capture_output=True, text=True, timeout=30)
            build_string = []
            if result.returncode != 0:
                build_string.append(f'Process exited with code "{result.returncode}"')
            if not result.stdout and not result.stderr:
                build_string.append("No output produced")
            else:
                build_string.append(f'STDOUT: "{result.stdout}"')
                build_string.append(f'STDERR: "{result.stderr}"')
            return "\n".join(build_string)

        
    except Exception as e:
        return f" Error: executing Python file: {e}"

