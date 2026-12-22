"""Keep the memory of one agent run in a dictionary.

Lesson 4 explains these functions. Later agent lessons import them
so every loop records actions and observations the same way.

state
  user_request   the question
  current_step   how many tool calls have finished
  max_steps      stop after this many tool calls
  actions        tool names already called
  observations   what each tool returned
  finished       True when the loop should stop
  final_answer   the reply shown to the user
"""


def create_state(user_request, max_steps=5):
    """Return a new state for one question."""
    state = {
        "user_request": user_request,
        "current_step": 0,
        "max_steps": max_steps,
        "actions": [],
        "observations": [],
        "finished": False,
        "final_answer": "",
    }
    return state


def add_action(state, action):
    """Remember that this tool was called."""
    state["actions"].append(action)


def record_observation(state, action, observation):
    """Save what the tool returned, with the step it came from."""
    note = {
        "current_step": state["current_step"],
        "action": action,
        "observation": observation,
    }
    state["observations"].append(note)


def next_step(state):
    """Count one finished tool call."""
    state["current_step"] = state["current_step"] + 1


def can_continue(state):
    """Return True while the loop is not finished and under the step limit."""
    if state["finished"]:
        return False
    if state["current_step"] >= state["max_steps"]:
        return False
    return True


def finish(state, answer):
    """Store the reply and stop the loop."""
    state["final_answer"] = answer
    state["finished"] = True
