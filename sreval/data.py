import ast
import json
import re
import urllib.request
from dataclasses import dataclass
from pathlib import Path

PATH = Path("data/sreval/python_function.jsonl")
REFERENCE_CHECK = Path("runs/sreval/reference_check.json")
URL = "https://raw.githubusercontent.com/AjaxZhan/SR-Eval/{commit}/dataset/python_function.jsonl"
STARTER = re.compile(r"starting with:\s*```(?:python)?\n?(.*?)```", re.S)


@dataclass
class Turn:
    turn_num: int
    instruction: str
    solution: str
    test: str


@dataclass
class Task:
    hash_id: str
    mt_id: int
    task_id: str
    turns: list[Turn]


def starter_code(task):
    code = STARTER.search(task.turns[0].instruction).group(1).strip()
    if "\n" not in code:
        code = code.replace("\\n", "\n")
    if "\n" not in code:
        code = "\n".join(re.findall(r"(from \S+ import .+?|import .+?|def .+?)(?= (?:from|import|def) |$)", code))
    if code.splitlines()[-1].startswith("def ") and not code.endswith(":"):
        code += ":"
    if code.endswith(":"):
        code += "\n    pass"
    ast.parse(code)
    return code + "\n"


def load(commit, subset="all", limit=None):
    if not PATH.exists():
        PATH.parent.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(URL.format(commit=commit), PATH)
    tasks = []
    for line in PATH.read_text().splitlines():
        r = json.loads(line)
        turns = [Turn(t["turn_num"], t["instruction"], t["solution"], t["test"]) for t in r["turn_datas"]]
        tasks.append(Task(r["hash_id"], r["mt_id"], r["metadata"]["task_id"], turns))
    if subset == "valid":
        valid = set(json.loads(REFERENCE_CHECK.read_text())["valid"])
        tasks = [t for t in tasks if t.hash_id in valid]
    elif subset != "all":
        tasks = [t for t in tasks if t.hash_id in subset or t.task_id in subset]
    return tasks[:limit] if limit else tasks
