# ai-engineering-lab

Hands-on lessons for building small AI features on your own machine. Finish the setup, then open each lesson folder in order. Read the lesson page first, then run the notebook from top to bottom.

## Project layout

```text
ai-engineering-lab/
├── setup/                       install Ollama and download the models
├── common/                      code shared by several lessons (chat client, tools, agent state)
├── 01_chat_assistant/           lesson 1
├── 02_answer_from_documents/    lesson 2
├── 03_call_a_tool/              lesson 3
├── 04_looping/                  lesson 4
├── .env                         server address and model name
└── pyproject.toml               packages, and the setting that installs common/
```

Each lesson folder has one page to read (`.md`) and one notebook to run (`.ipynb`).

## Setup

1. Follow [setup/01_ollama.md](setup/01_ollama.md). Install Ollama, start the local server, and download the chat model:

```bash
ollama pull qwen3:4b
```

2. Download the embedding model used by the document lesson, then check that both models are listed:

```bash
ollama pull nomic-embed-text
ollama list
```

`qwen3:4b` writes the replies. `nomic-embed-text` turns text into numbers so a question can be compared with a note.

3. Create `.env` in the project folder. These three values point the OpenAI client at the local server:

```text
BASE_URL=http://localhost:11434/v1
API_KEY=ollama
MODEL=qwen3:4b
```

`BASE_URL` must end in `/v1`. `API_KEY` is a placeholder. Ollama does not check it.

4. Install the packages and the `common/` folder into the project virtual environment:

```bash
uv sync
```

Choose `.venv` as the notebook kernel. That kernel can import `common`.

## Common code

[common/common.md](common/common.md) explains this folder. A lesson teaches an idea once. When a later lesson needs the same code again, that code moves into `common/` and the notebook imports it.

| File | What a notebook imports | First taught in |
| --- | --- | --- |
| [paths.py](common/paths.py) | `project_file(...)`, a full path inside the project | Lesson 2 |
| [chat_client.py](common/chat_client.py) | `load_chat_client()`, the chat client and the model name | Lesson 1 |
| [tool_client.py](common/tool_client.py) | `connect`, `list_tools`, `build_descriptions`, `execute_tool`, `disconnect` | Lesson 3 |
| [tool_server.py](common/tool_server.py) | Four office tools: leave, password, kettle, and rent | Lesson 3 |
| [agent_state.py](common/agent_state.py) | `create_state`, `add_action`, `record_observation`, `next_step`, `can_continue`, `finish` | Lesson 4 |

```python
from common.chat_client import load_chat_client

client, model = load_chat_client()
```

## Lessons

### 1. Local chat assistant

Folder: `01_chat_assistant/`

| Read or run | What it covers |
| --- | --- |
| [chat_assistant.md](01_chat_assistant/chat_assistant.md) | The request path, message roles, and why memory is a Python list |
| [01_build_chat_assistant.ipynb](01_chat_assistant/01_build_chat_assistant.ipynb) | One question, a call that forgets, a call that remembers, then a system instruction |

Ollama must be running before you start the cells. Type `quit` to leave the chat loop.

### 2. Answer from your own documents

Folder: `02_answer_from_documents/`

| Read or run | What it covers |
| --- | --- |
| [answer_from_documents.md](02_answer_from_documents/answer_from_documents.md) | Embeddings, cosine similarity, retrieval, the 0.5 cutoff, and the prompt |
| [01_search_and_answer.ipynb](02_answer_from_documents/01_search_and_answer.ipynb) | Score a question against four short notes, then answer from the closest note |

The notes are in `02_answer_from_documents/knowledge/`:

| File | Topic |
| --- | --- |
| `leave_policy.txt` | Paid leave days and notice |
| `password_rules.txt` | Password length and how often to change it |
| `kettle_manual.txt` | How to start and clean the kettle |
| `room_rental.txt` | Rent amount, due date, and notice |

A question that matches a note, such as "How many paid leave days do staff get?", should choose that file. "What time does the school bus arrive?" matches none of them. The notebook adds a note to the prompt only when the best score is above 0.5.

### 3. Choose and call a tool

Folder: `03_call_a_tool/`

| Read or run | What it covers |
| --- | --- |
| [call_a_tool.md](03_call_a_tool/call_a_tool.md) | The tool server, the planner, `await`, and where the tool sentence is stored |
| [01_choose_and_call_a_tool.ipynb](03_call_a_tool/01_choose_and_call_a_tool.ipynb) | Connect, choose one tool name, call it, then answer from the tool text |

The tools are in `common/tool_server.py`. The model only returns a tool name. Python calls the server. If no tool fits, the notebook says `I don't have an answer.`

### 4. Plan, act, and observe in a loop

Folder: `04_looping/`

| Read or run | What it covers |
| --- | --- |
| [looping.md](04_looping/looping.md) | The state dictionary, the plan-act-observe loop, and which calls need `await` |
| [01_plan_act_observe.ipynb](04_looping/01_plan_act_observe.ipynb) | Save each tool result, ask the planner again, then answer from the observations |

A question can need more than one tool. The planner returns one action at a time: a tool name, `finish`, or `none`. Python calls the tool and stores the sentence. The loop stops at `finish`, at `none`, or after 5 tool calls.

## Study order

1. Complete the setup, including `uv sync`.
2. Work through `01_chat_assistant`.
3. Work through `02_answer_from_documents`.
4. Work through `03_call_a_tool`.
5. Work through `04_looping`.
6. Read `common/common.md` once lesson 3 is done, so you know where shared code lives.
