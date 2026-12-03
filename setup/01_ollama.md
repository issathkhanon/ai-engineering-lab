# 01 — Ollama

First setup step for this lab. Ollama runs a model on your Mac and serves it at `http://localhost:11434`. A local model does not need an API key.

Official pages used for these commands:

- Install: https://ollama.com/download
- Quickstart: https://docs.ollama.com/quickstart
- macOS: https://docs.ollama.com/macos
- Homebrew formula: https://formulae.brew.sh/formula/ollama

macOS Sonoma (14) or newer is required. Apple silicon uses the GPU. An Intel Mac runs on the CPU only.

The first model below, `qwen3:4b`, is about 2.5 GB on the Ollama library (Q4_K_M, 4.02B parameters). Models are stored in `~/.ollama`.

## 1. Check whether Ollama is already installed

```bash
ollama --version
```

If this prints a version, skip install and go to step 3.

## 2. Install

Use one install path.

### Homebrew

```bash
brew install ollama
```

### Official install script

Use this when Homebrew is not available. macOS and Linux:

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

## 3. Start the server

Homebrew keeps the server running and starts it again at login:

```bash
brew services start ollama
```

Without Homebrew, start it in this terminal and leave that terminal open:

```bash
ollama serve
```

Check that the server answers:

```bash
curl http://localhost:11434
```

## 4. Download a model

```bash
ollama pull qwen3:4b
```

List what is on disk:

```bash
ollama ls
```

## 5. Run a chat in the terminal

```bash
ollama run qwen3:4b
```

Type a sentence, then leave the chat:

```text
/bye
```

See which models are loaded:

```bash
ollama ps
```

Stop that model:

```bash
ollama stop qwen3:4b
```

## 6. Send one local API request

This is the same call later experiments will make from Python. `stream` is `false`, so the reply comes back as one JSON object. Read the text in `message.content`.

```bash
curl http://localhost:11434/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3:4b",
    "messages": [
      {
        "role": "user",
        "content": "Say hello in one sentence."
      }
    ],
    "stream": false
  }'
```

## 7. Download the embedding model

The document-search lesson turns text into a list of numbers. That model is separate from `qwen3:4b`.

Download it:

```bash
ollama pull nomic-embed-text
```

Check that it is on this machine:

```bash
ollama list
```

`nomic-embed-text` should appear in the list before you run the document-search notebook.

## 8. Stop the Homebrew service

Run this only if you started Ollama with `brew services`:

```bash
brew services stop ollama
```
