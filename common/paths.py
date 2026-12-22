"""Find the project folder, the .env file, and other project files.

A notebook starts in its own lesson folder, such as 03_call_a_tool.
The same notebook can also be started from the project folder.
These helpers look for pyproject.toml, so both cases find the same files.
"""

from pathlib import Path


def project_root():
    """Return the folder that contains pyproject.toml."""
    # This file sits inside common/, so its parent folder is the project.
    here = Path(__file__).resolve()
    for folder in here.parents:
        if (folder / "pyproject.toml").exists():
            return folder
    return Path.cwd().resolve()


def find_env_file():
    """Return the .env file in the project folder."""
    return project_root() / ".env"


def project_file(*parts):
    """Return a path inside the project folder.

    Example: project_file("02_answer_from_documents", "knowledge")
    """
    return project_root().joinpath(*parts)
