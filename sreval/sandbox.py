import re
import subprocess
import uuid

LIMITS = ["--network", "none", "--memory", "4g", "--pids-limit", "256", "--cpus", "2", "--user", "1000:1000"]


class Sandbox:
    def __init__(self, workspace, image):
        self.name = f"sreval-{uuid.uuid4().hex[:12]}"
        subprocess.run(["docker", "run", "-d", "--rm", "--name", self.name, *LIMITS,
                        "-v", f"{workspace.resolve()}:/workspace", image, "sleep", "infinity"],
                       check=True, capture_output=True)

    def exec(self, cmd, timeout):
        cmd = 'for e in /workspace/.eggs/*.egg; do [ -e "$e" ] && PYTHONPATH="$PYTHONPATH:$e"; done; export PYTHONPATH\n' + cmd
        p = subprocess.run(["docker", "exec", "-w", "/workspace", self.name, "timeout", "-k", "5", str(timeout), "bash", "-c", cmd],
                           capture_output=True, text=True, errors="replace", timeout=timeout + 30)
        return p.returncode, p.stdout, p.stderr, p.returncode in (124, 137)

    def stop(self):
        subprocess.run(["docker", "rm", "-f", self.name], capture_output=True)


def evaluate(code, test, image, timeout=60):
    program = f"{code}\n\n{test}\n\nif __name__ == '__main__':\n    import unittest; unittest.main(verbosity=2)\n"
    try:
        p = subprocess.run(["docker", "run", "--rm", "-i", *LIMITS, "-w", "/tmp", image, "timeout", "-k", "5", str(timeout), "python", "-"],
                           input=program, capture_output=True, text=True, errors="replace", timeout=timeout + 60)
    except subprocess.TimeoutExpired:
        return {"status": "timeout", "detail": ""}
    out = p.stdout + p.stderr
    ran = re.search(r"^Ran (\d+) tests?", out, re.M)
    if p.returncode in (124, 137):
        status = "timeout"
    elif p.returncode == 0 and ran and int(ran.group(1)) > 0:
        status = "pass"
    elif ran and re.search(r"^FAILED \(failures=\d+\)$", out, re.M):
        status = "fail"
    else:
        status = "error"
    return {"status": status, "detail": out[-3000:]}
