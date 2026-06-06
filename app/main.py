import argparse
import json
import os
import sys
from openai import OpenAI

# ..custom
from app.env_config import API_KEY, BASE_URL
from app.tools import (
    advertise_bash_tool,
    advertise_read_tool,
    advertise_write_tool,
    execute_tool,
)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("-p", required=True)
    args = p.parse_args()

    if not API_KEY:
        raise RuntimeError("OPENROUTER_API_KEY is not set")

    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

    chat = client.chat.completions.create(
        model="anthropic/claude-haiku-4.5",
        messages=[{"role": "user", "content": args.p}],
        # advertise tools
        tools=[advertise_read_tool(), advertise_write_tool(), advertise_bash_tool()],
    )

    if not chat.choices or len(chat.choices) == 0:
        raise RuntimeError("no choices in response")

    messages = [{"role": "user", "content": args.p}]
    msg = chat.choices[0].message

    while msg.tool_calls:
        messages.append(msg)
        for tc in msg.tool_calls:
            print(
                f"Tool call: {tc.function.name}({tc.function.arguments})",
                file=sys.stderr,
            )
            result = execute_tool(tc.function.name, json.loads(tc.function.arguments))
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tc.id,
                    "content": result,
                }
            )

        chat = client.chat.completions.create(
            model="anthropic/claude-haiku-4.5",
            messages=messages,
            # advertise tools
            tools=[
                advertise_read_tool(),
                advertise_write_tool(),
                advertise_bash_tool(),
            ],
        )

        if not chat.choices or len(chat.choices) == 0:
            raise RuntimeError("no choices in response")
        msg = chat.choices[0].message

    print(msg.content)


if __name__ == "__main__":
    main()
