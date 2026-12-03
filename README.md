# ai-engineering-lab

Concept experiments for modern AI engineering. Finish the setup, then open each concept folder in order.

## Setup

1. [Ollama](setup/01_ollama.md). Install Ollama, start the local server, and download `qwen3:4b`.

## Lessons

### 1. Local chat assistant

Folder: `01_chat_assistant/`

| Read or run | What it covers |
| --- | --- |
| [chat_assistant.md](01_chat_assistant/chat_assistant.md) | The request path, message roles, and why memory is a Python list |
| [01_build_chat_assistant.ipynb](01_chat_assistant/01_build_chat_assistant.ipynb) | One question, a call that forgets, a call that remembers, then a system instruction |

The notebook reads `01_chat_assistant/.env`. Ollama must be running before you start the cells.
