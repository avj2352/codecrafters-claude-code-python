# advertise tools to the underlying LLM
from typing import Dict


# whitelist "Read" tool - as per openai tool specification
def advertise_read_tool() -> Dict:
    return {
        "type": "function",
        "function": {
            "name": "Read",
            "description": "Read and return the contents of a file",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {
                        "type": "string",
                        "description": "The path to the file to read",
                    }
                },
                "required": ["file_path"],
            },
        },
    }


# execute tool function
def execute_tool(name, arguments):
    if name == "Read":
        file_path = arguments["file_path"]
        try:
            with open(file_path, "r") as f:
                return f.read()
        except FileNotFoundError:
            return f"Error: file not found: {file_path}"
        except Exception as e:
            return f"Error reading file: {e}"
    return f"Unknown tool: {name}"
