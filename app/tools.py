# advertise tools to the underlying LLM
import os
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


# whitelist "Write" tool - as per openai tool specification
def advertise_write_tool() -> Dict:
    return {
        "type": "function",
        "function": {
            "name": "Write",
            "description": "Write content to a file",
            "parameters": {
                "type": "object",
                "required": ["file_path", "content"],
                "properties": {
                    "file_path": {
                        "type": "string",
                        "description": "The path of the file to write to",
                    },
                    "content": {
                        "type": "string",
                        "description": "The content to write to the file",
                    },
                },
            },
        },
    }


# execute read tool function
def execute_read_tool(arguments: Dict) -> str:
    file_path = arguments["file_path"]
    try:
        with open(file_path, "r") as f:
            return f.read()
    except FileNotFoundError:
        return f"Error: file not found: {file_path}"
    except Exception as e:
        return f"Error reading file: {e}"


# execute write tool function
def execute_write_tool(arguments: Dict) -> str:
    file_path = arguments["file_path"]
    content = arguments["content"]
    try:
        os.makedirs(os.path.dirname(file_path) or ".", exist_ok=True)
        with open(file_path, "w") as f:
            f.write(content)
        return "OK"
    except Exception as e:
        return f"Error writing file: {e}"


# execute tool function
def execute_tool(name, arguments):
    if name == "Read":
        return execute_read_tool(arguments=arguments)
    if name == "Write":
        return execute_write_tool(arguments=arguments)
    return f"Unknown tool: {name}"
