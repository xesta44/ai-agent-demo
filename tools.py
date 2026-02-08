"""
Custom tool definitions for the AI agent.
Tools extend the agent's capabilities beyond just conversation.
"""

from datetime import datetime


def get_current_time() -> str:
    """Get the current date and time."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S (%A)")


def calculate(expression: str) -> str:
    """Safely evaluate a math expression."""
    allowed = set("0123456789+-*/.() ")
    if not all(c in allowed for c in expression):
        return "Error: Invalid characters in expression"
    try:
        result = eval(expression)
        return str(result)
    except Exception as e:
        return f"Error: {e}"


# Tool registry
TOOLS = {
    "get_time": {
        "function": get_current_time,
        "description": "Get the current date and time",
        "parameters": [],
    },
    "calculate": {
        "function": calculate,
        "description": "Calculate a math expression",
        "parameters": ["expression"],
    },
}


def get_tools_description() -> str:
    """Format tool descriptions for the system prompt."""
    lines = ["Available tools:"]
    for name, tool in TOOLS.items():
        params = ", ".join(tool["parameters"]) if tool["parameters"] else "none"
        lines.append(f"  - {name}({params}): {tool['description']}")
    return "\n".join(lines)


def execute_tool(name: str, **kwargs) -> str:
    """Execute a tool by name."""
    if name not in TOOLS:
        return f"Unknown tool: {name}"
    return TOOLS[name]["function"](**kwargs)
