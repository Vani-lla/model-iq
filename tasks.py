import gzip
import json
import re
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

DATA = Path(__file__).parent / "data"
SOURCES = {
    "humaneval": "https://github.com/openai/human-eval/raw/master/data/HumanEval.jsonl.gz",
    "classeval": "https://github.com/FudanSELab/ClassEval/raw/master/data/ClassEval_data.json",
}
MAX_OUT = 1500


def fetch(name):
    path = DATA / SOURCES[name].split("/")[-1]
    if not path.exists():
        DATA.mkdir(exist_ok=True)
        urllib.request.urlretrieve(SOURCES[name], path)
    return path


def load_tasks(name):
    if name == "humaneval":
        with gzip.open(fetch(name), "rt") as f:
            rows = [json.loads(line) for line in f]
        return [
            {"task_id": r["task_id"], "kind": "function", "prompt": r["prompt"], "entry_point": r["entry_point"],
             "hidden": r["test"], "canonical": r["prompt"] + r["canonical_solution"]}
            for r in rows
        ]
    rows = json.loads(fetch(name).read_text())
    return [
        {"task_id": r["task_id"], "kind": "class", "prompt": r["skeleton"], "entry_point": r["class_name"],
         "hidden": r["test"], "test_classes": r["test_classes"], "canonical": r["solution_code"]}
        for r in rows
    ]


def run(program, timeout=10):
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / "program.py").write_text(program)
        try:
            return subprocess.run([sys.executable, "program.py"], capture_output=True, text=True, timeout=timeout, cwd=tmp)
        except subprocess.TimeoutExpired:
            return None


def error_type(stderr):
    lines = stderr.strip().splitlines()
    return lines[-1].split(":")[0] if lines else "unknown"


CLASS_RUNNER = """
import unittest, json
res = {}
for name in TEST_CLASSES:
    r = unittest.TextTestRunner(stream=open('/dev/null', 'w')).run(unittest.defaultTestLoader.loadTestsFromTestCase(globals()[name]))
    res[name] = r.testsRun > 0 and r.wasSuccessful()
print('__RES__' + json.dumps(res))
"""


def check(task, code):
    if task["kind"] == "function":
        result = run(f"{code}\n\n{task['hidden']}\n\ncheck({task['entry_point']})\n")
        if result is None:
            return False, "timeout", 0.0
        ok = result.returncode == 0
        return ok, "ok" if ok else error_type(result.stderr), float(ok)
    runner = CLASS_RUNNER.replace("TEST_CLASSES", repr(task["test_classes"]))
    result = run(f"{code}\n\n{task['hidden']}\n{runner}", timeout=30)
    if result is None:
        return False, "timeout", 0.0
    match = re.search(r"__RES__(.*)", result.stdout)
    if not match:
        return False, error_type(result.stderr), 0.0
    res = json.loads(match.group(1))
    failed = [name for name, ok in res.items() if not ok]
    return not failed, f"failed:{failed[0]}" if failed else "ok", 1 - len(failed) / len(res)


def run_visible(task, code):
    docs = re.sub(r">>>(?=\S)", ">>> ", task["prompt"].replace('"""', ""))
    if ">>>" not in docs:
        return "No visible examples for this task."
    program = (
        f"{code}\n\nimport doctest\n__test__ = {{'examples': {docs!r}}}\n"
        "print(doctest.testmod(optionflags=doctest.ELLIPSIS | doctest.NORMALIZE_WHITESPACE))\n"
    )
    result = run(program)
    if result is None:
        return "timeout after 10s"
    return (result.stdout + result.stderr)[-MAX_OUT:]
