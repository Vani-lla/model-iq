import re

from langchain_core.tools import tool

from tasks import MAX_OUT, run, run_visible

STATE = {"task": None, "code": ""}
DOCSTRING = re.compile(r'(?<=:\n)[ \t]*"""[\s\S]*?(?:"""|\n[ \t]*"")[ \t]*\n')


@tool
def write_code(code: str) -> str:
    """Save the complete Python solution (imports and full function or class definition). Overwrites the previous version."""
    STATE["code"] = DOCSTRING.sub("", code)
    return "saved"


@tool
def run_tests() -> str:
    """Run the examples from the task description against the saved solution and report failures."""
    return run_visible(STATE["task"], STATE["code"])


@tool
def run_python(snippet: str) -> str:
    """Run a Python snippet after the saved solution (e.g. your own asserts or prints). Returns stdout and stderr."""
    result = run(f"{STATE['code']}\n\n{snippet}\n")
    if result is None:
        return "timeout after 10s"
    return (result.stdout + result.stderr or f"exit code {result.returncode}, no output")[-MAX_OUT:]


TOOLS = {"write_code": write_code, "run_tests": run_tests, "run_python": run_python}
