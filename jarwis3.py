<<<<<<< HEAD
import pygame
import edge_tts
import asyncio
import json
import ollama
import speech_recognition as sr
#import winsound
import os
import time

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

VOICE = "en-US-AriaNeural"
pygame.mixer.init()

# ----------------------------
# VOICE ENGINE (NO MEDIA PLAYER)
# ----------------------------
VOICE = "en-US-AriaNeural"

async def safe_speak(text):
    try:
        await speak(text)
    except Exception as e:
        print("TTS error:", e)

async def speak(text: str):
    print("\n🤖 JARVIS:", text)

    file = f"voice_{int(time.time()*1000)}.mp3"

    communicate = edge_tts.Communicate(text, VOICE)
    await communicate.save(file)

    # 🔥 IMPORTANT: reset audio before loading new file
    if pygame.mixer.music.get_busy():
        pygame.mixer.music.stop()

    pygame.mixer.music.load(file)
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        await asyncio.sleep(0.1)


# ----------------------------
# SPEECH TO TEXT
# ----------------------------
recognizer = sr.Recognizer()


def listen():
    with sr.Microphone() as source:
        print("\n🎤 Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)

        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=6)
        except:
            return ""

    try:
        text = recognizer.recognize_google(audio)
        print("🧏 You said:", text)
        return text
    except:
        return ""


# ----------------------------
# SYSTEM PROMPT (FIXED + STRICT)
# ----------------------------
SYSTEM_PROMPT = """
You are JARVIS, a Windows AI assistant.

You ONLY output valid JSON.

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
  "arguments": {
    "path": "optional"
  }
}

STRICT RULES:
- NEVER invent tool names (NO music, NO browser, NO system)
- ANY file/folder action MUST use tool mode
- If unsure → use message mode
"""


def ask_llm(user_input: str):
    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_input},
        ],
    )
    return response["message"]["content"]


def clean(text: str):
    return text.replace("```json", "").replace("```", "").strip()


# ----------------------------
# MAIN LOOP
# ----------------------------
async def run():

    server_params = StdioServerParameters(
        command="uv",
        args=["run", "python", "server.py"],
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            await safe_speak("Jarvis online. Ready for commands.")

            while True:

                # 1. Voice input
                user_input = listen()

                if not user_input:
                    await safe_speak("I didn't catch that.")
                    continue

                if user_input.lower() in ["exit", "quit", "stop"]:
                    await safe_speak("Shutting down.")
                    break

                # 2. LLM
                llm_output = clean(ask_llm(user_input))
                print("\n🧠 RAW:", llm_output)

                try:
                    action = json.loads(llm_output)
                except:
                    await safe_speak("Sorry, I didn't understand that.")
                    continue

                # 3. MESSAGE MODE
                if action.get("type") == "message":
                    await safe_speak(action.get("content"))
                    continue
# 4. TOOL MODE
if action.get("type") == "tool":

    tool = action.get("tool")
    args = action.get("arguments", {})

    print(f"\n⚙️ TOOL: {tool}")
    print(f"📦 ARGS: {args}")

    # -------------------------
    # VALIDATION LAYER (IMPORTANT)
    # -------------------------
    if not tool:
        await safe_speak("No tool received.")
        continue

    if tool == "create_directory":
        path = args.get("path", "")

        # reject bad model output
        if (
            not isinstance(path, str)
            or not path.strip()
            or "Create directory" in path
            or "<" in path
        ):
            await safe_speak("Invalid path detected. Please try again.")
            continue

    # -------------------------
    # EXECUTE TOOL
    # -------------------------
    try:
        result = await session.call_tool(tool, args)
    except Exception as e:
        await safe_speak(f"Tool error: {str(e)}")
        continue

    for item in result.content:
        await safe_speak(item.text)

    continue


# ----------------------------
# START
# ----------------------------
if __name__ == "__main__":
=======
import pygame
import edge_tts
import asyncio
import json
import ollama
import speech_recognition as sr
#import winsound
import os
import time

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

VOICE = "en-US-AriaNeural"
pygame.mixer.init()

# ----------------------------
# VOICE ENGINE (NO MEDIA PLAYER)
# ----------------------------
VOICE = "en-US-AriaNeural"

async def safe_speak(text):
    try:
        await speak(text)
    except Exception as e:
        print("TTS error:", e)

async def speak(text: str):
    print("\n🤖 JARVIS:", text)

    file = f"voice_{int(time.time()*1000)}.mp3"

    communicate = edge_tts.Communicate(text, VOICE)
    await communicate.save(file)

    # 🔥 IMPORTANT: reset audio before loading new file
    if pygame.mixer.music.get_busy():
        pygame.mixer.music.stop()

    pygame.mixer.music.load(file)
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        await asyncio.sleep(0.1)


# ----------------------------
# SPEECH TO TEXT
# ----------------------------
recognizer = sr.Recognizer()


def listen():
    with sr.Microphone() as source:
        print("\n🎤 Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)

        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=6)
        except:
            return ""

    try:
        text = recognizer.recognize_google(audio)
        print("🧏 You said:", text)
        return text
    except:
        return ""


# ----------------------------
# SYSTEM PROMPT (FIXED + STRICT)
# ----------------------------
SYSTEM_PROMPT = """
You are JARVIS, a Windows AI assistant.

You ONLY output valid JSON.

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
  "arguments": {
    "path": "optional"
  }
}

STRICT RULES:
- NEVER invent tool names (NO music, NO browser, NO system)
- ANY file/folder action MUST use tool mode
- If unsure → use message mode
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
# MAIN LOOP
# ----------------------------
async def run():

    server_params = StdioServerParameters(
        command="uv",
        args=["run", "python", "server.py"],
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            await safe_speak("Jarvis online. Ready for commands.")

            while True:

                # 1. Voice input
                user_input = listen()

                if not user_input:
                    await safe_speak("I didn't catch that.")
                    continue

                if user_input.lower() in ["exit", "quit", "stop"]:
                    await safe_speak("Shutting down.")
                    break

                # 2. LLM
                llm_output = clean(ask_llm(user_input))
                print("\n🧠 RAW:", llm_output)

                try:
                    action = json.loads(llm_output)
                except:
                    await safe_speak("Sorry, I didn't understand that.")
                    continue

                # 3. MESSAGE MODE
                if action.get("type") == "message":
                    await safe_speak(action.get("content"))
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
                        await safe_speak(f"Tool error: {str(e)}")
                        continue

                    for item in result.content:
                        await safe_speak(item.text)

                    continue


# ----------------------------
# START
# ----------------------------
if __name__ == "__main__":
>>>>>>> 9b81e53a05b47c62e38f83bad03d59d641ce7007
    asyncio.run(run())