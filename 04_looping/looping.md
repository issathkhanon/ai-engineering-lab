# Plan, Act, and Observe in a Loop

Lesson 3 asked the model for one tool name, called that tool, and stopped. Some questions need more than one fact. This lesson keeps a record of what already happened and asks the planner again.

The notebook is `01_plan_act_observe.ipynb`. The connection helpers are in `common/tool_client.py`, the same file lesson 3 uses. The tools are still the four functions in `common/tool_server.py`. Read this page first, then run the notebook from top to bottom.

Ollama must be running, and `qwen3:4b` must be downloaded. This lesson does not use the embedding model.

## One question, several steps

```text
User: How often must a password be changed, and what button starts the kettle?
        |
        v
Step 0  planner sees an empty record
        |
        v
        get_password_rule
        |
        v
        "Change it every 90 days." is saved
        |
        v
Step 1  planner sees that observation, so it chooses a different tool
        |
        v
        get_kettle_step
        |
        v
        "Press the red button to start boiling." is saved
        |
        v
Step 2  planner sees both observations
        |
        v
        finish
        |
        v
Answer model writes one reply from both observations
```

The planner still does not answer the user. Each time, it returns one next action. Python runs that action, saves the sentence, and asks again.

## The state is the memory

The loop keeps one dictionary. Every step reads it and writes back into it.

```text
state
  user_request   the question
  current_step   how many tool calls have finished
  max_steps      stop after this many tool calls
  actions        tool names already called
  observations   the sentence each tool returned
  finished       True when the loop should stop
  final_answer   the reply shown to the user
```

The functions that create and change this dictionary live in `common/agent_state.py`. Later agent lessons import the same file, so every loop keeps its memory the same way.

`actions` and `observations` are lists. A list grows with `.append(...)`. `.add(...)` belongs to a set, so it fails on these lists.

`current_step` starts at 0. After each tool call, the notebook adds 1. `can_continue` stays true while `finished` is false and `current_step` is still below `max_steps`. The limit is 5 so a confused planner cannot call tools forever.

## Three replies from the planner

| Reply | Meaning | What Python does |
| --- | --- | --- |
| `get_password_rule` | Call this tool | Call it, append the name, append the sentence, add 1 to the step |
| `finish` | The observations already answer the question | Write the final answer and stop |
| `none` | No tool fits | Write the final answer and stop |

`none` with an empty observation list produces `I don't have an answer.` The answer step is told to use only the observation text.

## Which functions need await

`list_tools`, `execute_tool`, `connect`, and `disconnect` talk to the tool server. They are `async def` functions, so the notebook calls them with `await`.

`build_descriptions`, `planner`, and `format_answer` only work with strings already in memory. They are normal functions. A normal function is called by its name. Putting `await` in front of it raises `TypeError`.

```text
await list_tools()            talks to the server
build_descriptions(tools)     builds a string in Python
planner(state, descriptions)  one chat request, then returns the text
await execute_tool(action)    talks to the server
format_answer(state)          one chat request, then returns the text
```

## Lesson order

1. Build a state by hand and take one fake step, with no model.
2. Open the tool server from lesson 3.
3. List the tools and build the description string.
4. Ask the planner for the next action.
5. Call the tool, or stop on `finish` or `none`.
6. Repeat until the planner stops or the step limit is reached.
7. Write the final answer from the observations.
8. Close the connection.
