<<<<<<< HEAD
import asyncio
import json
import ollama

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


SYSTEM_PROMPT = """
You are a Windows AI assistant.

You have two modes:

------------------------------------------------
1. NORMAL CHAT MODE
------------------------------------------------
If the user is asking:
- what can you do
- help
- questions
- explanations

Respond ONLY:

{
  "type": "message",
  "content": "your natural language answer"
}

------------------------------------------------
2. TOOL MODE
------------------------------------------------
If the user asks to:
- create folders
- open apps
- list files

Respond ONLY:

{
  "type": "tool",
  "tool": "<tool_name>",
  "arguments": {
    "path": "..."
  }
}

------------------------------------------------
AVAILABLE TOOLS:

create_directory(path: string)
open_notepad()
list_directory(path: string)

RULES:
- ONLY valid JSON
- NO markdown
- NO extra text
"""


def ask_llm(user_input: str):
    response = ollama.chat(
        model="llama3.2:1b",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_input},
        ],
    )
    return response["message"]["content"]


def clean_json(text: str):
    """Removes markdown fences safely"""
    text = text.strip()
    if "```" in text:
        text = text.replace("```json", "").replace("```", "").strip()
    return text


async def run(user_input: str):

    server_params = StdioServerParameters(
        command="uv",
        args=["run", "python", "server.py"],
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            # 1. Ask LLM
            llm_output = clean_json(ask_llm(user_input))

            print("\n🧠 RAW Ollama response:\n", llm_output)

            # 2. Parse JSON safely
            try:
                action = json.loads(llm_output)
            except Exception as e:
                print("❌ Invalid JSON from LLM")
                print("Error:", e)
                return

            action_type = action.get("type")

            # -----------------------------
            # CHAT MODE
            # -----------------------------
            if action_type == "message":
                print("\n🤖 Assistant:", action.get("content"))
                return

            # -----------------------------
            # TOOL MODE
            # -----------------------------
            if action_type == "tool":
                tool = action.get("tool")
                args = action.get("arguments", {})

                if not tool:
                    print("❌ No tool returned")
                    return

                print(f"\n⚙️ Calling tool: {tool}")
                print(f"📦 Args: {args}")

                try:
                    result = await session.call_tool(tool, args)
                except Exception as e:
                    print("❌ Tool execution failed:", e)
                    return

                for item in result.content:
                    print("\n✅ RESULT:", item.text)

                return

            # -----------------------------
            # UNKNOWN RESPONSE
            # -----------------------------
            print("❌ Unknown response type:", action)


if __name__ == "__main__":
    user_input = input("👉 What do you want?: ")
=======
import asyncio
import json
import ollama

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


SYSTEM_PROMPT = """
You are a Windows AI assistant.

You have two modes:

------------------------------------------------
1. NORMAL CHAT MODE
------------------------------------------------
If the user is asking:
- what can you do
- help
- questions
- explanations

Respond ONLY:

{
  "type": "message",
  "content": "your natural language answer"
}

------------------------------------------------
2. TOOL MODE
------------------------------------------------
If the user asks to:
- create folders
- open apps
- list files

Respond ONLY:

{
  "type": "tool",
  "tool": "<tool_name>",
  "arguments": {
    "path": "..."
  }
}

------------------------------------------------
AVAILABLE TOOLS:

create_directory(path: string)
open_notepad()
list_directory(path: string)

RULES:
- ONLY valid JSON
- NO markdown
- NO extra text
"""


def ask_llm(user_input: str):
    response = ollama.chat(
        model="llama3.2:1b",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_input},
        ],
    )
    return response["message"]["content"]


def clean_json(text: str):
    """Removes markdown fences safely"""
    text = text.strip()
    if "```" in text:
        text = text.replace("```json", "").replace("```", "").strip()
    return text


async def run(user_input: str):

    server_params = StdioServerParameters(
        command="uv",
        args=["run", "python", "server.py"],
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            # 1. Ask LLM
            llm_output = clean_json(ask_llm(user_input))

            print("\n🧠 RAW Ollama response:\n", llm_output)

            # 2. Parse JSON safely
            try:
                action = json.loads(llm_output)
            except Exception as e:
                print("❌ Invalid JSON from LLM")
                print("Error:", e)
                return

            action_type = action.get("type")

            # -----------------------------
            # CHAT MODE
            # -----------------------------
            if action_type == "message":
                print("\n🤖 Assistant:", action.get("content"))
                return

            # -----------------------------
            # TOOL MODE
            # -----------------------------
            if action_type == "tool":
                tool = action.get("tool")
                args = action.get("arguments", {})

                if not tool:
                    print("❌ No tool returned")
                    return

                print(f"\n⚙️ Calling tool: {tool}")
                print(f"📦 Args: {args}")

                try:
                    result = await session.call_tool(tool, args)
                except Exception as e:
                    print("❌ Tool execution failed:", e)
                    return

                for item in result.content:
                    print("\n✅ RESULT:", item.text)

                return

            # -----------------------------
            # UNKNOWN RESPONSE
            # -----------------------------
            print("❌ Unknown response type:", action)


if __name__ == "__main__":
    user_input = input("👉 What do you want?: ")
>>>>>>> 9b81e53a05b47c62e38f83bad03d59d641ce7007
    asyncio.run(run(user_input))