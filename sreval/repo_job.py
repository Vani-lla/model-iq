import ast
import json
import re
import subprocess
import sys
import textwrap
import time


NOISE = re.compile(r"Deprecat|^\s*!!\s*$|\*{10}|PEP 517|pip install --use-pep517|fetch_build_eggs|warning: no previously-included|"
                   r"^\s*(running|writing|reading|copying|creating|adding|removing|Searching|Best match|Processing|Installed|"
                   r"Finished processing|hard linking|making hard links)\b")


def replace_function(job):
    with open(job["file"]) as f:
        lines = f.readlines()
    signature = job["signature"][0]
    current, decorators = signature - 1, []
    while current > 0:
        line = lines[current - 1].strip()
        if line.startswith("@") or (decorators and not line.endswith(")")):
            decorators.insert(0, current - 1)
            current -= 1
        else:
            break
    start = decorators[0] if decorators else signature - 1
    indent = job["indent"] - 4 if job["indent"] >= 4 else job["indent"]
    code = textwrap.indent(textwrap.dedent(job["code"]), " " * indent)
    with open(job["file"], "w") as f:
        f.write("".join(lines[:start] + [code, "\n"] + lines[job["body"][1]:]))


def insertion_point(body):
    last = 0
    for i, node in enumerate(body):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith("test_"):
            last = i + 1
    return last or len(body)


def insert_tests(job):
    import astor
    with open(job["test_file"]) as f:
        tree = ast.parse(f.read())
    new = ast.parse(textwrap.dedent(job["test_code"])).body
    body = tree.body
    if job["test_class"]:
        body = next(n for n in ast.walk(tree) if isinstance(n, ast.ClassDef) and n.name == job["test_class"]).body
    position = insertion_point(body)
    body[position:position] = new
    with open(job["test_file"], "w") as f:
        f.write(astor.to_source(tree))


def main():
    with open(sys.argv[1]) as f:
        job = json.load(f)
    try:
        replace_function(job)
        insert_tests(job)
    except Exception as e:
        print(json.dumps({"status": "error", "detail": f"setup failed: {e!r}"}))
        return
    deadline, status, runs = time.time() + job["timeout"], "pass", []
    for selector in job["selectors"]:
        try:
            p = subprocess.run(["python", "setup.py", "pytest", "--addopts", selector], capture_output=True, text=True,
                               timeout=max(deadline - time.time(), 1))
        except subprocess.TimeoutExpired:
            status = "timeout"
            runs.append(f"{selector}: timeout")
            break
        output = "\n".join(l for l in (p.stdout + p.stderr).splitlines() if l.strip() and not NOISE.search(l))
        entry = f"{selector}: exit {p.returncode}\n{output[-2500:]}"
        runs.insert(0, entry) if p.returncode else runs.append(entry)
        if p.returncode != 0 and status == "pass":
            status = "fail" if p.returncode == 1 else "error"
    print(json.dumps({"status": status, "detail": "\n\n".join(runs)[-3000:]}))


if __name__ == "__main__":
    main()
