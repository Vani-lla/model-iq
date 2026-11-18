"""Benchmarks: HumanEval (function level) and ClassEval (class level, multi-method).

Each task is normalised to a dict with:
    task_id, prompt, entry_point, kind ("function" | "class"), hidden (raw hidden tests), steps
`steps` is the list of units the agent has to produce (1 function or N methods).
Hidden tests are never shown to the agent. Visible tests = doctest examples already present in the prompt.
"""
import ast
import doctest
import gzip
import json
import re
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"
SOURCES = {
    "humaneval": ("https://github.com/openai/human-eval/raw/master/data/HumanEval.jsonl.gz", DATA_DIR / "HumanEval.jsonl.gz"),
    "classeval": ("https://github.com/FudanSELab/ClassEval/raw/master/data/ClassEval_data.json", DATA_DIR / "ClassEval_data.json"),
}


def _fetch(name):
    url, path = SOURCES[name]
    if not path.exists():
        DATA_DIR.mkdir(exist_ok=True)
        urllib.request.urlretrieve(url, path)
    return path


def load_humaneval():
    with gzip.open(_fetch("humaneval"), "rt") as f:
        rows = [json.loads(line) for line in f]
    return [
        {
            "task_id": r["task_id"],
            "kind": "function",
            "prompt": r["prompt"],
            "entry_point": r["entry_point"],
            "hidden": r["test"],
            "steps": [r["entry_point"]],
            "canonical": r["prompt"] + r["canonical_solution"],
        }
        for r in rows
    ]


def load_classeval():
    rows = json.loads(_fetch("classeval").read_text())
    return [
        {
            "task_id": r["task_id"],
            "kind": "class",
            "prompt": r["skeleton"],
            "entry_point": r["class_name"],
            "hidden": r["test"],
            "test_classes": r["test_classes"],
            "steps": [m["method_name"] for m in r["methods_info"]],
            "methods": {m["method_name"]: m["method_description"] for m in r["methods_info"]},
            "dependencies": {m["method_name"]: m["dependencies"] for m in r["methods_info"]},
            "canonical": r["solution_code"],
        }
        for r in rows
    ]


LOADERS = {"humaneval": load_humaneval, "classeval": load_classeval}


def load_tasks(name="humaneval"):
    return LOADERS[name]()


def _run(program, timeout):
    """Run in a fresh temporary directory: ClassEval tests create files (csv, db, zip) in the cwd."""
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "program.py"
        path.write_text(program)
        try:
            return subprocess.run([sys.executable, "program.py"], capture_output=True, text=True, timeout=timeout, cwd=tmp)
        except subprocess.TimeoutExpired:
            return None


def _error_type(stderr):
    lines = stderr.strip().splitlines()
    return lines[-1].split(":")[0] if lines else "unknown"


# ---------- hidden tests (final metric) ----------

def check(task, code, timeout=10):
    """Hidden-test verdict. Returns (passed, error, unit_pass_rate)."""
    if task["kind"] == "function":
        result = _run(f"{code}\n\n{task['hidden']}\n\ncheck({task['entry_point']})\n", timeout)
        if result is None:
            return False, "timeout", 0.0
        ok = result.returncode == 0
        return ok, "ok" if ok else _error_type(result.stderr), float(ok)
    # class level: run every test class separately -> method-level pass rate + class-level success
    runner = (
        "\nimport unittest, json, sys\n"
        "res = {}\n"
        f"for name in {task['test_classes']!r}:\n"
        "    suite = unittest.defaultTestLoader.loadTestsFromTestCase(globals()[name])\n"
        "    r = unittest.TextTestRunner(stream=open('/dev/null', 'w'), verbosity=0).run(suite)\n"
        "    res[name] = [r.testsRun, len(r.failures), len(r.errors)]\n"
        "print('__RES__' + json.dumps(res))\n"
    )
    result = _run(f"{code}\n\n{task['hidden']}\n{runner}", timeout * 3)
    if result is None:
        return False, "timeout", 0.0
    match = re.search(r"__RES__(.*)", result.stdout)
    if not match:
        return False, _error_type(result.stderr), 0.0
    res = json.loads(match.group(1))
    ok_units = [run > 0 and fail == 0 and err == 0 for run, fail, err in res.values()]
    passed = all(ok_units)
    first_bad = next((n for n, ok in zip(res, ok_units) if not ok), None)
    return passed, "ok" if passed else f"failed:{first_bad}", sum(ok_units) / len(ok_units)


# ---------- visible tests (the only feedback the agent may see) ----------

def _doctest_source(task):
    """Concatenate all docstrings of the prompt (so closing quotes never leak into expected output)."""
    try:
        tree = ast.parse(task["prompt"])
        nodes = [n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.ClassDef, ast.Module))]
        text = "\n\n".join(ast.get_docstring(n) or "" for n in nodes)
    except SyntaxError:
        text = task["prompt"]
    # a few ClassEval docstrings write ">>>x" without the space doctest requires
    return re.sub(r">>>(?=\S)", ">>> ", text)


def visible_examples(task):
    """Doctest examples embedded in the prompt (HumanEval docstring / ClassEval method docstrings)."""
    try:
        return doctest.DocTestParser().get_examples(_doctest_source(task))
    except ValueError:
        return []


def run_visible(task, code, timeout=10):
    """Run doctest examples from the prompt against `code`. Returns a short textual report for the agent."""
    if not visible_examples(task):
        return {"n": 0, "failed": 0, "report": "No visible examples for this task."}
    program = (
        f"{code}\n\n"
        "import doctest, json\n"
        f"_src = {_doctest_source(task)!r}\n"
        "_t = doctest.DocTestParser().get_doctest(_src, dict(globals()), 'visible', None, 0)\n"
        "_out = []\n"
        "_r = doctest.DocTestRunner(optionflags=doctest.ELLIPSIS | doctest.NORMALIZE_WHITESPACE)\n"
        "_r.run(_t, out=_out.append)\n"
        "print('__VIS__' + json.dumps({'n': _r.tries, 'failed': _r.failures, 'report': ''.join(_out)[-2000:]}))\n"
    )
    result = _run(program, timeout)
    if result is None:
        return {"n": -1, "failed": -1, "report": "Timeout while running visible examples."}
    match = re.search(r"__VIS__(.*)", result.stdout)
    if not match:
        return {"n": -1, "failed": -1, "report": result.stderr.strip()[-2000:] or "Program crashed."}
    return json.loads(match.group(1))
