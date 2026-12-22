"""Open a tool server and call one tool by name.

Lessons 3 and 4 import these functions. By default they open
common/tool_server.py. A later lesson can pass its own server file:

    await connect("05_next_lesson/my_tools.py")

connect, list_tools, execute_tool, and disconnect are async because
they talk to another program. build_descriptions only joins strings,
so it is a normal function.
"""

from pathlib import Path

from fastmcp import Client

from common.paths import project_file

_client = None


def default_server_path():
    """Return the shared tool server in common/."""
    return project_file("common", "tool_server.py")


async def connect(server_path=None):
    """Start the tool server and leave it open for later notebook cells."""
    global _client
    if server_path is None:
        server_path = default_server_path()
    else:
        server_path = Path(server_path)
        if not server_path.is_absolute():
            server_path = project_file(server_path)

    _client = Client(server_path)
    # A notebook cannot wrap later cells in `async with`, so the
    # connection is opened here and closed by disconnect().
    await _client.__aenter__()


async def disconnect():
    """Stop the server. The three None values mean no error was raised."""
    global _client
    if _client is None:
        return
    await _client.__aexit__(None, None, None)
    _client = None


def _require_client():
    if _client is None:
        raise RuntimeError("Run await connect() before using the tool server.")
    return _client


async def list_tools():
    """Return the tool list from the open server."""
    client = _require_client()
    return await client.list_tools()


def build_descriptions(tools):
    """Turn the tool list into the text the planner reads."""
    description = ""
    for tool in tools:
        line = "Tool Name: " + tool.name + "\n"
        line = line + "Description: " + tool.description + "\n"
        description = description + line
    return description


async def execute_tool(tool_name, arguments=None):
    """Call one tool and return the sentence it sent back."""
    client = _require_client()
    if arguments is None:
        arguments = {}
    result = await client.call_tool(tool_name, arguments)
    return result.content[0].text
