"""Tools exposed to the agent. Which subset is bound is an experimental variable (see harness.py --tools)."""
from pathlib import Path

from langchain_core.tools import tool

from tasks import _run, check, run_visible

SOLUTION = Path(__file__).parent / "workspace" / "solution.py"
# set by the harness before every task: {"task": dict, "feedback": "visible" | "oracle"}
CONTEXT = {"task": None, "feedback": "visible"}
MAX_OUT = 1500


def current_code():
    return SOLUTION.read_text() if SOLUTION.exists() else ""


@tool
def write_code(code: str) -> str:
    """Save the complete Python solution (imports and full function or class definition). Overwrites the previous version."""
    SOLUTION.parent.mkdir(exist_ok=True)
    SOLUTION.write_text(code)
    return "saved"


@tool
def run_python(snippet: str) -> str:
    """Run a Python snippet after the saved solution (e.g. your own asserts or prints). Returns stdout/stderr."""
    r = _run(f"{current_code()}\n\n{snippet}\n", timeout=10)
    if r is None:
        return "timeout after 10s"
    out = (r.stdout + ("\n[stderr]\n" + r.stderr if r.stderr else "")).strip()
    return (out or f"exit code {r.returncode}, no output")[-MAX_OUT:]


@tool
def run_tests() -> str:
    """Run the available tests against the saved solution and report failures."""
    task, code = CONTEXT["task"], current_code()
    if not code:
        return "No solution saved yet. Call write_code first."
    if CONTEXT["feedback"] == "oracle":  # upper bound: hidden-test verdict (never used for the main metric comparison)
        passed, error, rate = check(task, code)
        return "all tests passed" if passed else f"FAILED ({error}); unit pass rate {rate:.2f}"
    v = run_visible(task, code)
    if v["n"] <= 0:
        return v["report"]
    return f"{v['n'] - v['failed']}/{v['n']} examples passed.\n{v['report']}"[-MAX_OUT:]


TOOLS = {"write": write_code, "python": run_python, "tests": run_tests}
