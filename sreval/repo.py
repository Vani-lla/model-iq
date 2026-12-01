import ast
import json
import re
import shutil
import subprocess
import tarfile
import tempfile
import textwrap
import urllib.request
from dataclasses import dataclass
from functools import partial
from pathlib import Path

from . import agent_cc, plain
from .data import Turn
from .prompts import repo_agent_system, repo_plain_edit, repo_plain_task
from .sandbox import LIMITS

DATA = Path("data/sreval_repo")
SOURCE = DATA / "Source_Code"
TASKS = DATA / "python_repository.jsonl"
DEVEVAL = DATA / "deveval_data.jsonl"
REFERENCE_CHECK = Path("runs/sreval_repo/reference_check.json")
HARNESS = Path(__file__).resolve().parent
SKIP = shutil.ignore_patterns(".git")
TASKS_URL = "https://raw.githubusercontent.com/AjaxZhan/SR-Eval/{commit}/dataset/python_repository.jsonl"
DEVEVAL_URL = "https://raw.githubusercontent.com/seketeam/DevEval/{commit}/data.tar.gz"


@dataclass
class RepoTask:
    hash_id: str
    mt_id: int
    task_id: str
    kind: str
    project: str
    file: str
    signature: list[int]
    body: list[int]
    indent: int
    tests: list[str]
    turns: list[Turn]

    @property
    def name(self):
        return self.task_id.split(".")[-1]

    @property
    def cls(self):
        return self.task_id.split(".")[-2] if self.kind == "method" else None

    @property
    def target(self):
        return f"method `{self.cls}.{self.name}`" if self.cls else f"function `{self.name}`"


def download(cfg):
    DATA.mkdir(parents=True, exist_ok=True)
    if not TASKS.exists():
        urllib.request.urlretrieve(TASKS_URL.format(commit=cfg["sreval_commit"]), TASKS)
    if not DEVEVAL.exists():
        archive = DATA / "deveval_data.tar.gz"
        urllib.request.urlretrieve(DEVEVAL_URL.format(commit=cfg["deveval_commit"]), archive)
        with tarfile.open(archive) as tar:
            DEVEVAL.write_bytes(tar.extractfile("data.jsonl").read())


def load(cfg, subset="all", limit=None):
    download(cfg)
    meta = {}
    for line in DEVEVAL.read_text().splitlines():
        d = json.loads(line)
        meta[d["namespace"]] = d
    tasks = []
    for line in TASKS.read_text().splitlines():
        r = json.loads(line)
        m = meta[r["metadata"]["task_id"]]
        turns = [Turn(int(t["turn_num"]), t["instruction"], t["solution"], t["test"]) for t in r["turn_datas"]]
        tasks.append(RepoTask(r["hash_id"], r["mt_id"], r["metadata"]["task_id"], m["type"], m["project_path"],
                              str(Path(m["completion_path"]).relative_to(m["project_path"])),
                              m["signature_position"], m["body_position"], m["indent"], m["tests"], turns))
    if subset == "valid":
        valid = set(json.loads(REFERENCE_CHECK.read_text())["valid"])
        tasks = [t for t in tasks if t.hash_id in valid]
    elif subset != "all":
        tasks = [t for t in tasks if t.hash_id in subset or t.task_id in subset or t.project in subset]
    return tasks[:limit] if limit else tasks


def source_lines(task):
    return (SOURCE / task.project / task.file).read_text().splitlines(keepends=True)


def signature_text(task):
    return textwrap.dedent("".join(source_lines(task)[task.signature[0] - 1:task.signature[1]]))


def contexts_above(task):
    return "".join(source_lines(task)[:task.signature[0] - 1])


def node_span(node):
    return min([d.lineno for d in node.decorator_list] + [node.lineno]), node.end_lineno


def find_function(tree, task):
    scopes = [tree]
    if task.cls:
        scopes = [n for n in ast.walk(tree) if isinstance(n, ast.ClassDef) and n.name == task.cls]
    for scope in scopes:
        for node in scope.body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == task.name:
                return node
    return None


def remove_original_tests(workspace, task):
    by_file = {}
    for selector in task.tests:
        file, *rest = selector.split("::")
        by_file.setdefault(file, []).append(rest)
    for file, names in by_file.items():
        path = workspace / file
        lines = path.read_text().splitlines(keepends=True)
        tree = ast.parse("".join(lines))
        spans = []
        for parts in names:
            scope = tree.body
            if len(parts) == 2:
                cls = next((n for n in ast.walk(tree) if isinstance(n, ast.ClassDef) and n.name == parts[0]), None)
                scope = cls.body if cls else []
            spans += [node_span(n) for n in scope if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name == parts[-1]]
        for start, end in sorted(set(spans), reverse=True):
            del lines[start - 1:end]
        path.write_text("".join(lines))


def prepare(task, workspace, names):
    shutil.copytree(SOURCE / task.project, workspace, ignore=SKIP, dirs_exist_ok=True)
    path = workspace / task.file
    lines = path.read_text().splitlines(keepends=True)
    stub = lines[task.signature[0] - 1:task.signature[1]] + [" " * task.indent + "pass\n"]
    path.write_text("".join(lines[:task.signature[0] - 1] + stub + lines[task.body[1]:]))
    remove_original_tests(workspace, task)
    return repo_agent_system(names, task)


def restore(task, workspace, turn):
    lines = source_lines(task)
    start = task.signature[0] - 1
    while start > 0 and lines[start - 1].strip().startswith("@"):
        start -= 1
    code = textwrap.indent(textwrap.dedent(turn.solution).rstrip("\n") + "\n", " " * max(task.indent - 4, 0))
    path = workspace / task.file
    path.write_text("".join(lines[:start] + [code] + lines[task.body[1]:]))
    return path


def extract(task, workspace):
    source = (workspace / task.file).read_text()
    try:
        node = find_function(ast.parse(source), task)
    except SyntaxError:
        return ""
    if node is None:
        return ""
    start, end = node_span(node)
    return textwrap.dedent("".join(source.splitlines(keepends=True)[start - 1:end]))


def selectors(task, turn):
    file, *rest = task.tests[0].split("::")
    prefix = f"{file}::{rest[0]}" if len(rest) == 2 else file
    return [f"{prefix}::{name}" for name in re.findall(r"^(?:async )?def (\w+)", textwrap.dedent(turn.test), re.M)]


def evaluate(task, turn, code, cfg):
    if not code.strip():
        return {"status": "error", "detail": "target function not found in the file, or the file does not parse"}
    file, *rest = task.tests[0].split("::")
    job = {"file": task.file, "signature": task.signature, "body": task.body, "indent": task.indent, "code": code,
           "test_file": file, "test_class": rest[0] if len(rest) == 2 else None, "test_code": turn.test,
           "selectors": selectors(task, turn), "timeout": cfg["eval_timeout"]}
    with tempfile.TemporaryDirectory(dir=DATA) as tmp:
        work = Path(tmp)
        shutil.copytree(SOURCE / task.project, work / "repo", ignore=SKIP)
        (work / "job.json").write_text(json.dumps(job))
        try:
            p = subprocess.run(["docker", "run", "--rm", *LIMITS, "-v", f"{work.resolve()}:/work", "-v", f"{HARNESS}:/harness:ro",
                                "-w", "/work/repo", cfg["image"], "python", "/harness/repo_job.py", "/work/job.json"],
                               capture_output=True, text=True, errors="replace", timeout=cfg["eval_timeout"] + 120)
        except subprocess.TimeoutExpired:
            return {"status": "timeout", "detail": ""}
        try:
            return json.loads(p.stdout.strip().splitlines()[-1])
        except (IndexError, json.JSONDecodeError):
            return {"status": "error", "detail": (p.stdout + p.stderr)[-3000:]}


def plain_prompt(task, turn, previous):
    if turn.turn_num == 1:
        return repo_plain_task(contexts_above(task), turn.instruction, signature_text(task))
    return repo_plain_edit(contexts_above(task), previous, turn.instruction)


RUNS = Path("runs/sreval_repo")
agent_run = partial(agent_cc.run_task, prepare=prepare, extract=extract, restore=restore)
plain_run = partial(plain.run_task, prompt=plain_prompt, system=None)


def runner(condition):
    return plain_run if condition == "plain" else agent_run


def warm(cfg, workers=4):
    from concurrent.futures import ThreadPoolExecutor
    tasks = load(cfg)
    test_files = {}
    for t in tasks:
        test_files.setdefault(t.project, t.tests[0].split("::")[0])

    def run(project):
        p = subprocess.run(["docker", "run", "--rm", "--user", "1000:1000", "-v", f"{(SOURCE / project).resolve()}:/work/repo",
                            "-w", "/work/repo", cfg["image"], "python", "setup.py", "pytest", "--addopts",
                            f"--collect-only -q {test_files[project]}"],
                           capture_output=True, text=True, errors="replace", timeout=900)
        return project, p.returncode, (p.stdout + p.stderr)[-600:]

    with ThreadPoolExecutor(workers) as pool:
        for project, code, tail in pool.map(run, sorted(test_files)):
            print(f"{'OK ' if code == 0 else 'ERR'} {project} (exit {code})" + ("" if code == 0 else "\n    " + tail.replace("\n", "\n    ")), flush=True)


if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["warm"]:
        warm(json.loads(Path("config_sreval_repo.json").read_text()))
