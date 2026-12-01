PLAIN_SYSTEM = """You are an expert programmer. Your task is to provide a code solution within a single Markdown code block for the given programming problem. Do not include any direct execution commands, test cases, or usage examples within the code block.

Please write code in PYTHON and wrap it in a markdown code block:
```python
<your_code_here>
```
"""


def plain_task(instruction):
    return f"programming problem:\n{instruction.strip()}\n"


def plain_edit(previous_code, instruction):
    return f"""I will provide you with a code snippet and an edit instruction. Your task is to edit the code to suit the needs.

Previous Code:
```python
{previous_code}
```

New edit instruction:
{instruction.strip()}
"""


def agent_system(tools):
    lines = [
        "You are a coding agent working in /workspace. The user's program lives in solution.py.",
        "The user gives requirements one at a time. Each message refines or extends the existing code; keep earlier behaviour unless the user asks to change it.",
        "Read a file before editing it, and prefer small, targeted edits." if "Edit" in tools else "Read a file before overwriting it.",
    ]
    if "Bash" in tools:
        lines.append("You may run Python with Bash to check your work, for example a quick script with asserts. Scratch files are fine, but only solution.py is graded.")
    lines.append("Make changes with the tools; code that only appears in your reply is ignored. When the requested change is done, reply with a one-sentence summary and no tool call.")
    return "\n".join(lines)


def repo_plain_task(context, requirement, signature):
    return f"""Please complete a Python function that solves the following requirement in a markdown code block:
## The contexts above the function:
```Python
{context}
```
## Requirement
{requirement}
## Output Format
The function should be put in a markdown code block, you should start with:
```python
{signature}
```
"""


def repo_plain_edit(context, previous_code, requirement):
    return f"""I will provide you with a code snippet and an edit instruction. Your task is to edit the code to suit the needs.
## The contexts above the function:
```Python
{context}
```
## Previous Code:
```python
{previous_code}
```
Please write a Python function that solves the following requirement in a markdown code block:
{requirement}
"""


def repo_agent_system(tools, task):
    lines = [
        f"You are a coding agent working in /workspace, a copy of the {task.project.split('/')[-1]} repository.",
        f"The user's requests are about the {task.target} in {task.file} (line {task.signature[0]}). Its body is currently empty.",
        "The user gives requirements one at a time. Each message refines or extends that code; keep earlier behaviour unless the user asks to change it.",
        f"Only that {task.kind} is graded: changes anywhere else, including new helper functions, are discarded.",
        "Read a file before editing it, and prefer small, targeted edits." if "Edit" in tools else "Read a file before overwriting it.",
    ]
    if "Bash" in tools:
        lines.append("You may run Python with Bash to check your work, for example a quick script or the repository's tests. There is no network access.")
    lines.append("Make changes with the tools; code that only appears in your reply is ignored. When the requested change is done, reply with a one-sentence summary and no tool call.")
    return "\n".join(lines)
