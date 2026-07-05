<<<<<<< HEAD
import asyncio
import json
import ollama
import speech_recognition as sr
import edge_tts
import os

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


# ----------------------------
# VOICE ENGINE (Edge TTS)
# ----------------------------
VOICE = "en-US-AriaNeural"


async def speak(text: str):
    print("\n🤖 JARVIS:", text)

    communicate = edge_tts.Communicate(text, VOICE)
    await communicate.save("voice.mp3")

    os.system("start voice.mp3")


# ----------------------------
# SPEECH TO TEXT
# ----------------------------
recognizer = sr.Recognizer()


def listen():
    with sr.Microphone() as source:
        print("\n🎤 Listening...")
        recognizer.adjust_for_ambient_noise(source)

        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        print("🧏 You said:", text)
        return text
    except Exception:
        return ""


# ----------------------------
# SYSTEM PROMPT (IMPORTANT)
# ----------------------------
SYSTEM_PROMPT = """
You are JARVIS, a Windows AI assistant.

You control the user's computer via tools.

RULES:
- ALWAYS respond in JSON
- NEVER explain outside JSON

TWO MODES:

1. MESSAGE MODE:
{
  "type": "message",
  "content": "reply to user"
}

2. TOOL MODE:
{
  "type": "tool",
  "tool": "create_directory | open_notepad | list_directory",
  "arguments": {}
}

IMPORTANT:
If user wants ANY action → MUST use tool mode.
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


def clean(text: str):
    return text.replace("```json", "").replace("```", "").strip()


# ----------------------------
# MAIN JARVIS LOOP
# ----------------------------
async def run():

    server_params = StdioServerParameters(
        command="uv",
        args=["run", "python", "server.py"],
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            await speak("Jarvis online. I am ready.")

            while True:

                # 1. Voice input
                user_input = listen()

                if not user_input:
                    await speak("I didn't hear anything.")
                    continue

                if user_input.lower() in ["exit", "quit", "stop"]:
                    await speak("Shutting down.")
                    break

                # 2. Ask LLM
                llm_output = clean(ask_llm(user_input))

                print("\n🧠 RAW:", llm_output)

                try:
                    action = json.loads(llm_output)
                except:
                    await speak("I could not understand that command.")
                    continue

                # 3. MESSAGE MODE
                if action.get("type") == "message":
                    await speak(action.get("content"))
                    continue

                # 4. TOOL MODE
                if action.get("type") == "tool":

                    tool = action.get("tool")
                    args = action.get("arguments", {})

                    print(f"\n⚙️ TOOL: {tool}")
                    print(f"📦 ARGS: {args}")

                    try:
                        result = await session.call_tool(tool, args)
                    except Exception as e:
                        await speak(f"Tool failed: {str(e)}")
                        continue

                    for item in result.content:
                        await speak(item.text)

                    continue


# ----------------------------
# START
# ----------------------------
if __name__ == "__main__":
=======
import asyncio
import json
import ollama
import speech_recognition as sr
import edge_tts
import os

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


# ----------------------------
# VOICE ENGINE (Edge TTS)
# ----------------------------
VOICE = "en-US-AriaNeural"


async def speak(text: str):
    print("\n🤖 JARVIS:", text)

    communicate = edge_tts.Communicate(text, VOICE)
    await communicate.save("voice.mp3")

    os.system("start voice.mp3")


# ----------------------------
# SPEECH TO TEXT
# ----------------------------
recognizer = sr.Recognizer()


def listen():
    with sr.Microphone() as source:
        print("\n🎤 Listening...")
        recognizer.adjust_for_ambient_noise(source)

        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        print("🧏 You said:", text)
        return text
    except Exception:
        return ""


# ----------------------------
# SYSTEM PROMPT (IMPORTANT)
# ----------------------------
SYSTEM_PROMPT = """
You are JARVIS, a Windows AI assistant.

You control the user's computer via tools.

RULES:
- ALWAYS respond in JSON
- NEVER explain outside JSON

TWO MODES:

1. MESSAGE MODE:
{
  "type": "message",
  "content": "reply to user"
}

2. TOOL MODE:
{
  "type": "tool",
  "tool": "create_directory | open_notepad | list_directory",
  "arguments": {}
}

IMPORTANT:
If user wants ANY action → MUST use tool mode.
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


def clean(text: str):
    return text.replace("```json", "").replace("```", "").strip()


# ----------------------------
# MAIN JARVIS LOOP
# ----------------------------
async def run():

    server_params = StdioServerParameters(
        command="uv",
        args=["run", "python", "server.py"],
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            await speak("Jarvis online. I am ready.")

            while True:

                # 1. Voice input
                user_input = listen()

                if not user_input:
                    await speak("I didn't hear anything.")
                    continue

                if user_input.lower() in ["exit", "quit", "stop"]:
                    await speak("Shutting down.")
                    break

                # 2. Ask LLM
                llm_output = clean(ask_llm(user_input))

                print("\n🧠 RAW:", llm_output)

                try:
                    action = json.loads(llm_output)
                except:
                    await speak("I could not understand that command.")
                    continue

                # 3. MESSAGE MODE
                if action.get("type") == "message":
                    await speak(action.get("content"))
                    continue

                # 4. TOOL MODE
                if action.get("type") == "tool":

                    tool = action.get("tool")
                    args = action.get("arguments", {})

                    print(f"\n⚙️ TOOL: {tool}")
                    print(f"📦 ARGS: {args}")

                    try:
                        result = await session.call_tool(tool, args)
                    except Exception as e:
                        await speak(f"Tool failed: {str(e)}")
                        continue

                    for item in result.content:
                        await speak(item.text)

                    continue


# ----------------------------
# START
# ----------------------------
if __name__ == "__main__":
>>>>>>> 9b81e53a05b47c62e38f83bad03d59d641ce7007
    asyncio.run(run())