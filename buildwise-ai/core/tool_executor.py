"""
BuildWise AI - Tool Execution Engine

Maps Claude's requested tool names to approved Python functions.

Claude cannot execute Python directly.
Only functions registered in TOOL_HANDLERS can run.
"""

from tools.document_tools import (
    equipment_lookup,
    technical_query_lookup,
    search_documents
)


# Allowlist of functions Claude is permitted to invoke.
TOOL_HANDLERS = {
    "equipment_lookup": equipment_lookup,
    "technical_query_lookup": technical_query_lookup,
    "document_search": search_documents
}


def execute_tool(tool_name: str, tool_input: dict) -> dict:
    """
    Execute one registered tool safely.

    Unknown tools and invalid arguments are rejected.
    """

    if tool_name not in TOOL_HANDLERS:
        return {
            "status": "error",
            "message": f"Tool '{tool_name}' is not registered."
        }

    if not isinstance(tool_input, dict):
        return {
            "status": "error",
            "message": "Tool input must be a JSON object."
        }

    handler = TOOL_HANDLERS[tool_name]

    # Validate arguments against the expected function.
    expected_arguments = {
        "equipment_lookup": {"equipment_tag"},
        "technical_query_lookup": {"query_id"},
        "document_search": {"search_query"}
    }

    required = expected_arguments[tool_name]

    if set(tool_input.keys()) != required:
        return {
            "status": "error",
            "message": (
                f"Invalid arguments for {tool_name}. "
                f"Expected: {sorted(required)}"
            )
        }

    argument_value = next(iter(tool_input.values()))

    if not isinstance(argument_value, str) or not argument_value.strip():
        return {
            "status": "error",
            "message": "Tool argument must be a non-empty string."
        }

    try:
        result = handler(**tool_input)

        if not isinstance(result, dict):
            return {
                "status": "error",
                "message": "Tool returned an unexpected result."
            }

        return result

    except Exception:
        # Do not expose internal paths, credentials, or stack traces
        # to Claude or the end user.
        return {
            "status": "error",
            "message": "The requested tool could not be executed."
        }