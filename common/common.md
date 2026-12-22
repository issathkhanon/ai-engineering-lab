# Common Code Shared by the Lessons

Each lesson teaches one new idea. Some code is needed again in later lessons: loading `.env`, creating the chat client, and opening the tool server. Copying that code into every notebook makes each notebook longer, and a fix in one copy does not reach the others.

This folder keeps that repeated code in one place. A notebook imports it with one line.

```text
ai-engineering-lab/
├── common/                      shared code
│   ├── paths.py                 find the project folder and files in it
│   ├── chat_client.py           load .env and create the chat client
│   ├── tool_client.py           open the tool server and call a tool
│   ├── tool_server.py           four office tools used by lessons 3 and 4
│   └── agent_state.py           the memory of one agent run
├── 01_chat_assistant/
├── 02_answer_from_documents/
├── 03_call_a_tool/
└── 04_looping/
```

## The rule for this folder

A lesson explains an idea first. When a later lesson needs that same code again, the code moves here.

```text
Lesson 1 teaches .env and the OpenAI client
        |
        v
chat_client.py keeps those steps
        |
        v
Lessons 2, 3, and 4 call load_chat_client()
```

New ideas stay in the notebook. The planner prompt, the embedding steps, and the loop itself are each written in their own lesson, because writing them is the lesson.

## How a notebook finds this folder

A notebook in `03_call_a_tool/` cannot see a folder beside it by default. Python looks for modules only in certain places.

`pyproject.toml` tells `uv` to install `common/` into the project virtual environment:

```toml
[tool.uv.build-backend]
module-name = "common"
module-root = ""
```

`uv sync` reads that setting. After that, any notebook that uses the `.venv` kernel can write:

```python
from common.chat_client import load_chat_client
```

The install points at this folder. It does not copy the files. An edit to `common/chat_client.py` is used the next time a notebook imports it. Restart the kernel after an edit, because a running kernel keeps the version it already imported.

```text
notebook in 03_call_a_tool/
        |
        |  from common.tool_client import connect
        v
.venv knows where common/ is
        |
        v
common/tool_client.py
```

## paths.py

Notebooks do not all start in the same folder. A relative path such as `Path("knowledge")` works from `02_answer_from_documents/` and fails from the project folder.

`paths.py` starts from its own file location, walks up to the folder that contains `pyproject.toml`, and builds paths from there.

| Function | Returns |
| --- | --- |
| `project_root()` | The project folder |
| `find_env_file()` | The `.env` file in the project folder |
| `project_file("02_answer_from_documents", "knowledge")` | The full path to that folder |

## chat_client.py

`load_chat_client()` does the three steps from lesson 1:

1. Load `.env` from the project folder.
2. Read `BASE_URL`, `API_KEY`, and `MODEL`.
3. Create the `OpenAI` client pointed at Ollama.

```python
from common.chat_client import load_chat_client

client, model = load_chat_client()
```

It returns two values. The first is the client that sends requests. The second is the model name for `model=...`.

## tool_client.py

Lessons 3 and 4 both open the tool server and call tools. The functions are:

| Function | Kind | What it does |
| --- | --- | --- |
| `connect(server_path=None)` | async | Starts the server and keeps it open |
| `list_tools()` | async | Returns the tool list |
| `build_descriptions(tools)` | normal | Joins names and docstrings into one string for the planner |
| `execute_tool(name, arguments=None)` | async | Calls one tool and returns its sentence |
| `disconnect()` | async | Stops the server |

Async functions talk to another program, so they need `await`. `build_descriptions` only joins strings, so it is called without `await`.

```python
await connect()
tools = await list_tools()
tool_descriptions = build_descriptions(tools)
text = await execute_tool("get_leave_rule")
await disconnect()
```

`connect()` opens `common/tool_server.py` by default. A later lesson can open its own server instead:

```python
await connect("05_next_lesson/my_tools.py")
```

## tool_server.py

This is the FastMCP server with four tools: leave, password, kettle, and rent. Lesson 3 explains how each docstring becomes the tool description. Lesson 4 calls the same tools in a loop.

You can also start it alone from the project folder:

```bash
uv run python common/tool_server.py
```

The notebooks do not need that command. `connect()` starts the server for them.

## agent_state.py

An agent loop must remember what it already did. Lesson 4 keeps that memory in one dictionary, called the state. Later agent lessons use the same dictionary, so the functions live here.

```text
state
  user_request   the question
  current_step   how many tool calls have finished
  max_steps      stop after this many tool calls
  actions        tool names already called
  observations   what each tool returned
  finished       True when the loop should stop
  final_answer   the reply shown to the user
```

| Function | What it changes |
| --- | --- |
| `create_state(user_request, max_steps=5)` | Returns a new state with empty lists |
| `add_action(state, action)` | Appends the tool name to `actions` |
| `record_observation(state, action, observation)` | Appends the step, the tool name, and the result to `observations` |
| `next_step(state)` | Adds 1 to `current_step` |
| `can_continue(state)` | Returns `True` while not finished and under `max_steps` |
| `finish(state, answer)` | Stores the reply and sets `finished` to `True` |

```python
from common.agent_state import create_state, add_action, record_observation

state = create_state("When is the room rent due?")
add_action(state, "get_rent_due")
record_observation(state, "get_rent_due", "Rent is due on the 5th.")
```

The planner and the loop stay in each lesson notebook. Those are where lessons differ.

## Adding something new

When a new lesson needs code that an earlier lesson already taught:

1. Put the function in the right file here, or add a new file such as `embeddings.py`.
2. Give the function a short docstring that says what it returns.
3. Import it in the notebook.
4. Mention the file in the lesson page so a student knows where to look.
