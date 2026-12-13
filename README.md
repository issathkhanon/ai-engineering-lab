# ai-engineering-lab

Hands-on lessons for building small AI features on your own machine. Finish the setup, then open each lesson folder in order. Read the lesson page first, then run the notebook from top to bottom.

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

3. The notebooks read `.env` from the project folder or the lesson folder. These three values point the OpenAI client at the local server:

```text
BASE_URL=http://localhost:11434/v1
API_KEY=ollama
MODEL=qwen3:4b
```

`BASE_URL` must end in `/v1`. `API_KEY` is a placeholder. Ollama does not check it. Use the project virtual environment as the notebook kernel.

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
| [tool_server.py](03_call_a_tool/tool_server.py) | Four small tools: leave, password, kettle, and rent |
| [01_choose_and_call_a_tool.ipynb](03_call_a_tool/01_choose_and_call_a_tool.ipynb) | Connect, choose one tool name, call it, then answer from the tool text |

The model only returns a tool name. Python calls `tool_server.py`. If no tool fits, the notebook says `I don't have an answer.`

## Study order

1. Complete the Ollama setup and run `ollama list`.
2. Work through `01_chat_assistant`.
3. Work through `02_answer_from_documents`.
4. Work through `03_call_a_tool`.
