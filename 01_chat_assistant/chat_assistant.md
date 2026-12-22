# Build a Local Chat Assistant

This lesson connects Python to a model running on your own machine. The model is `qwen3:4b`, served by Ollama. The notebook is `01_build_chat_assistant.ipynb`. Read this page first, then run the notebook from top to bottom.

Complete [the Ollama setup](../setup/01_ollama.md) before this lesson. Ollama must be running, and `qwen3:4b` must already be downloaded.

## What you are building

A chat assistant is a loop:

1. You type a message.
2. Python sends that message to the model.
3. The model returns text.
4. Python prints the text.
5. The loop starts again.

```text
You
 |
 |  "What is the capital of India?"
 v
Python client
 |
 |  POST /v1/chat/completions
 v
Ollama at http://localhost:11434
 |
 |  runs qwen3:4b
 v
Reply text
 |
 v
Printed in the notebook
```

The model does not see your screen. It sees only the list of messages you send in that request.

## The three settings

The notebook reads three values from `.env` through `load_chat_client()` in `common/chat_client.py`. Later lessons call that same function. The values stay out of the lesson code so you can change the model without editing every notebook.

| Name | Example | Meaning |
| --- | --- | --- |
| `BASE_URL` | `http://localhost:11434/v1` | Where the OpenAI-style API lives |
| `API_KEY` | `ollama` | A placeholder. The local server does not check it |
| `MODEL` | `qwen3:4b` | The model Ollama should run |

`/v1` is required. The Python client adds `/chat/completions` to `BASE_URL`.

```text
BASE_URL                         client adds              final address
http://localhost:11434/v1   +   /chat/completions   =   .../v1/chat/completions
```

Without `/v1`, the request goes to an address Ollama does not serve, and the call returns 404.

Ollama also has its own address, `http://localhost:11434/api/chat`. The curl command in the setup guide uses that address. This lesson uses the `/v1` address because the `openai` package speaks that protocol.

## One request

A request has two pieces the model needs: which model to run, and the messages.

```text
messages = [
    {"role": "user", "content": "What is the capital of India?"}
]
```

`role` says who spoke. `content` is the text.

| Role | Who it is |
| --- | --- |
| `system` | Instructions for the assistant, such as "answer in two sentences" |
| `user` | The person typing |
| `assistant` | The model’s earlier reply |

Put a `system` message first when you want to give the assistant a job. The role name is lowercase. The travel-guide loop in the notebook starts with this instruction and keeps it in the list:

```text
[ system: "You are a friendly travel guide. Reply in at most 3 short sentences." ]
[ user: "I am going to Malaysia soon. What should I see and eat?" ]
```

The reply object is nested. The sentence you want is not the whole object.

```text
response
└── choices[0]
    └── message
        ├── role = "assistant"
        └── content = "The capital of India is New Delhi."
```

`choices` is a list because an API can return more than one answer. This lesson asks for one answer, so the text is always at `choices[0]`.

## A chat that forgets

Each call is separate. The model does not keep your previous call unless you send that text again.

```text
Call 1 sends:  [ user: "My name is Khan." ]
Call 2 sends:  [ user: "What is my name?" ]

Call 2 does not contain the name.
The model can only guess.
```

The first loop in the notebook works this way. It feels like a conversation on screen, but each turn sends only the newest line.

## A chat that remembers

Memory in this lesson is a Python list. After each reply, you append both sides of the turn, then send the whole list next time.

```text
Start
[]

After you say your name
[ user: "My name is Khan." ]

After the model answers
[ user: "My name is Khan." ]
[ assistant: "Hello Khan." ]

After you ask a follow-up
[ user: "My name is Khan." ]
[ assistant: "Hello Khan." ]
[ user: "What is my name?" ]
```

The model can answer "Khan" because the name is inside the list you sent. Nothing was stored inside the model.

That list grows on every turn. A long chat sends a long list every time. Later lessons can trim or summarize old turns. This lesson keeps every turn so the idea stays visible.

## What to notice while it runs

`qwen3:4b` may pause before the reply appears. It spends that time deciding the answer. The notebook prints only `message.content`, which is the final text.

Type `quit` to leave either loop. The check uses `lower()`, so `Quit` and `QUIT` also stop the loop.

## Lesson order

1. Load `.env` and create the client.
2. Send one question and print `choices[0].message.content`.
3. Send a second question alone, and see that the name was forgotten.
4. Send the same two questions as one growing list, and see that the name is remembered.
5. Run the interactive loop and stop it with `quit`.
6. Start a second loop with a `system` message so the assistant stays a travel guide.
