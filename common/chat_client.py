"""Load the local chat settings and build the OpenAI client.

Lesson 1 explains these steps. Every later lesson calls
load_chat_client() instead of writing them again:

1. Find .env in the project folder
2. Read BASE_URL, API_KEY, and MODEL
3. Point the OpenAI client at the local Ollama server
"""

import os

from dotenv import load_dotenv
from openai import OpenAI

from common.paths import find_env_file


def load_chat_client():
    """Return (client, model_name) for the local Ollama server."""
    env_path = find_env_file()
    # override=True replaces values already stored in this kernel.
    # That matters after you edit .env and run the cell again.
    load_dotenv(env_path, override=True)

    base_url = os.getenv("BASE_URL")
    api_key = os.getenv("API_KEY", "ollama")
    model_name = os.getenv("MODEL")

    if base_url is None or model_name is None:
        raise RuntimeError(
            f"Set BASE_URL and MODEL in {env_path}. BASE_URL must end in /v1."
        )

    client = OpenAI(base_url=base_url, api_key=api_key)
    print("Server:", base_url)
    print("Model:", model_name)
    return client, model_name
