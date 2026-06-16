import os
import subprocess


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

