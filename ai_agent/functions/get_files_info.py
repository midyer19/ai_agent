import os 
from google import genai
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

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Lists content in a specified file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Gets the contents of a certain file.",
            ),
        },
    ),
)

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the selected python file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to python file",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of arguments to pass to the Python file",
            ),
        },
    ),
)

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes to a certain file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to file to wirte to.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to file.",
            ),
        },
    ),
)



def get_files_info(working_directory, directory="."):
        
    try:
        abs_working_directory = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_working_directory, directory))
        valid_target_dir = os.path.commonpath([abs_working_directory, target_dir]) == abs_working_directory
        

        if not valid_target_dir:
            return (f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
        if not os.path.isdir(target_dir):
            return (f'Error: "{directory}" is not a directory')

        lines = []
        for name in os.listdir(target_dir):
            path = os.path.join(target_dir, name)
            file_size = os.path.getsize(path)
            dir_bool = os.path.isdir(path)
            lines.append(f"- {name}: file_size={file_size} bytes, is_dir={dir_bool}")
        return "\n".join(lines)



        # for i in os.listdir(target_dir):
        #     try:
                
        #         file_size = os.path.getsize(f'{target_dir}/{i}')
        #         try:
        #             dir_bool = os.path.isdir(f'{target_dir}/{i}')
        #             print(f"- {i}: file_size={file_size} bytes, is_dir={dir_bool}")
        #         except:
        #             raise print("Error: Could not confirm if 'is directory'")

        #     except:
        #         raise print("Error: Could not get file size")
    except Exception as e:
        return f'Error: {e}'