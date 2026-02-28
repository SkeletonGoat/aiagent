import os.path
from config import MAX_CHARS
from google.genai import types


def get_file_content(working_directory, file_path):
    try:
        abs_dir = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(abs_dir, file_path))
        if os.path.commonpath([abs_dir, target_path]) != abs_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        with open(target_path, "r") as f:
            file_content_str = f.read(MAX_CHARS)
            if f.read(1):
                file_content_str += (
                    f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                )
        return file_content_str

    except Exception as e:
        return f'Error reading file "{file_path}": {e}'
    


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Obtains file content and prints them upto 10000 characters",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path":types.Schema(
                type=types.Type.STRING,
                description="File path to obtain content from"
            )
        },
        required=["file_path"]
    )
)
    

    
