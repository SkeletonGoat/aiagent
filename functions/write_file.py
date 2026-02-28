import os
from google.genai import types


def write_file(working_directory, file_path, content):
    try:
        abs_dir = os.path.abspath(working_directory)
        abs_path = os.path.normpath(os.path.join(abs_dir, file_path))
        if os.path.commonpath([abs_dir, abs_path]) != abs_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(abs_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        os.makedirs(os.path.dirname(abs_path), exist_ok=True)
        with open(abs_path, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    
    except Exception as e:
        return f'Error writing to file: {e}'
    


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Take the content file and writes it into the designated file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path":types.Schema(
                type=types.Type.STRING,
                description="File path to write into"
            ),
            "content":types.Schema(
                type=types.Type.STRING,
                description="content of what is to be written into the selected file"
            )
        },
        required=["file_path","content"]
    )
)