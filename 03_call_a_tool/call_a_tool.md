# Choose and Call a Tool

This lesson connects two programs. A small tool server holds the facts. The notebook asks a chat model which tool to call, calls that tool, and then asks the model to answer from the tool text.

The notebook is `01_choose_and_call_a_tool.ipynb`. The server is `common/tool_server.py`. The connection helpers are in `common/tool_client.py`. Lesson 4 uses both files again, so they live in the shared `common/` folder. Read this page first, then run the notebook from top to bottom.

Ollama must be running, and `qwen3:4b` must be downloaded. This lesson does not use the embedding model.

## Two programs

```text
tool_server.py                notebook
-----------------             ---------------------------
get_leave_rule                1. connect to the server
get_password_rule             2. read the tool list
get_kettle_step               3. ask the model for one tool name
get_rent_due                  4. call that tool
                              5. ask the model to answer from the tool text
```

The model does not run the tool. It only returns a name such as `get_leave_rule`. Python calls the server. The server returns the sentence.

```text
User: How many paid leave days do staff get each year?
        |
        v
Planner model
        |
        v
get_leave_rule
        |
        v
Python calls the tool server
        |
        v
"Staff get 12 paid leave days each year."
        |
        v
Answer model writes the reply from that sentence
```

If no tool fits, the planner returns `none`. The notebook then prints `I don't have an answer.` and does not call a tool.

```text
User: How do I book a bus?
        |
        v
Planner model
        |
        v
none
        |
        v
I don't have an answer.
```

## Why the docstring matters

Each function in `common/tool_server.py` has a docstring. FastMCP turns that docstring into the tool description. The planner sees the name and the description, not the Python code.

```text
def get_kettle_step() -> str:
    """Return which button starts the kettle."""
```

becomes:

```text
Tool Name: get_kettle_step
Description: Return which button starts the kettle.
```

A clear description makes the choice easier. "What button starts the kettle?" matches `get_kettle_step`. It should not match `get_leave_rule`.

## The four tools

| Tool | User request that should select it | Text the tool returns |
| --- | --- | --- |
| `get_leave_rule` | How many paid leave days do staff get each year? | Staff get 12 paid leave days each year. |
| `get_password_rule` | How often must a password be changed? | A password needs 8 characters, one number, one uppercase letter, and a change every 90 days. |
| `get_kettle_step` | What button starts the kettle? | Press the red button to start boiling. |
| `get_rent_due` | When is the room rent due? | The rent is 8000 rupees per month, due on the 5th. |

## Connect, then await

The notebook and the server talk through the Model Context Protocol, or MCP. The client starts `tool_server.py` and keeps that process open.

`connect` and `list_tools` are async functions. Calling `connect()` only creates the task. `await connect()` runs it and waits until the server is open.

A notebook cell cannot wrap the later cells in `async with`, so the notebook opens the connection in one cell and closes it in the last cell.

## A missing argument is not None

This function requires two values:

```python
async def execute_tool(tool_name, arguments):
```

`execute_tool(tool_name)` fails before the function starts, because `arguments` was not passed. A default applies only when it is written in the definition:

```python
async def execute_tool(tool_name, arguments=None):
```

The tool calls in this lesson take no arguments, so `None` is turned into an empty dictionary before the call.

## Where the sentence is

`call_tool` returns a result object. The sentence is in `result.content[0].text`. `execute_tool` returns that sentence, so the answer step can place it in the prompt.

## Lesson order

1. Open the connection to `tool_server.py`.
2. List the tools and build one description string.
3. Ask the planner for a tool name.
4. Call the tool when the name is not `none`.
5. Ask the answer model to use only the tool text.
6. Close the connection.
