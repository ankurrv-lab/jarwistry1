from mcp.server.fastmcp import FastMCP
from pathlib import Path
import subprocess

mcp = FastMCP("WindowsAgent")


# -------- TOOL 1 --------
@mcp.tool()
def create_directory(path: str) -> str:
    try:
        p = Path(path)

        if p.exists():
            return f"❌ Already exists: {path}"

        p.mkdir(parents=True)
        return f"✅ Created folder: {path}"

    except Exception as e:
        return f"❌ Error: {str(e)}"


# -------- TOOL 2 --------
@mcp.tool()
def open_notepad() -> str:
    subprocess.Popen(["notepad.exe"])
    return "✅ Notepad opened"


# -------- TOOL 3 --------
@mcp.tool()
def list_directory(path: str) -> str:
    try:
        p = Path(path)

        if not p.exists():
            return "❌ Path does not exist"

        items = "\n".join([x.name for x in p.iterdir()])
        return items or "(empty folder)"

    except Exception as e:
        return str(e)


# -------- RUN SERVER --------
if __name__ == "__main__":
    print("SERVER STARTED")
    mcp.run(transport="stdio")