"""Four small tools that lessons 3 and 4 call.

Each docstring below becomes the tool description the planner reads.
The planner never sees the Python code inside a function.
"""

from fastmcp import FastMCP

mcp = FastMCP("Office tools")


@mcp.tool()
def get_leave_rule() -> str:
    """Return how many paid leave days a staff member gets each year."""
    return "Staff get 12 paid leave days each year."


@mcp.tool()
def get_password_rule() -> str:
    """Return the password length and how often a password must be changed."""
    return (
        "A password must have at least 8 characters, one number, "
        "and one uppercase letter. Change it every 90 days."
    )


@mcp.tool()
def get_kettle_step() -> str:
    """Return which button starts the kettle."""
    return "Press the red button to start boiling."


@mcp.tool()
def get_rent_due() -> str:
    """Return the room rent amount and the day it is due."""
    return "The room rent is 8000 rupees per month. Rent is due on the 5th day of each month."


if __name__ == "__main__":
    mcp.run()
