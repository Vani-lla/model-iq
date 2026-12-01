import shlex
import time
from collections import Counter
from pathlib import Path

from langchain_core.tools import tool

MAX_OUT = 10_000
CONDITIONS = {
    "plain": [],
    "cc_full": ["Bash", "Read", "Grep", "Glob", "Edit"],
    "cc_nobash": ["Read", "Grep", "Glob", "Edit"],
    "cc_write": ["Bash", "Read", "Grep", "Glob", "Write"],
}


class ToolError(Exception):
    pass


class Session:
    def __init__(self, workspace, sandbox):
        self.root = workspace.resolve()
        self.sandbox = sandbox
        self.read = set()
        self.new_turn()

    def new_turn(self):
        self.edit_failures = Counter()
        self.bash_log = []
        self.truncated = 0

    def path(self, file_path):
        p = Path(file_path)
        if p.is_absolute():
            if not p.is_relative_to("/workspace"):
                raise ToolError("path is outside /workspace")
            p = p.relative_to("/workspace")
        full = (self.root / p).resolve()
        if not full.is_relative_to(self.root):
            raise ToolError("path is outside /workspace")
        return full

    def container_path(self, file_path):
        return str(Path("/workspace") / self.path(file_path).relative_to(self.root))

    def clip(self, text):
        if len(text) <= MAX_OUT:
            return text
        self.truncated += 1
        return f"[output truncated, showing the last {MAX_OUT} chars]\n" + text[-MAX_OUT:]


def tool_error(e):
    return f"Error: {e}"


def make_tools(s, names):
    def edit_failure(reason, message):
        s.edit_failures[reason] += 1
        raise ToolError(message)

    @tool
    def Read(file_path: str, offset: int = 1, limit: int = 2000) -> str:
        """Read a text file. Returns numbered lines like `cat -n`. offset is the first line to show (1-based), limit the number of lines."""
        p = s.path(file_path)
        if not p.is_file():
            raise ToolError("file not found")
        lines = p.read_text().splitlines()
        s.read.add(p)
        chunk = lines[max(offset, 1) - 1:max(offset, 1) - 1 + limit]
        if not chunk:
            return "(empty file)" if not lines else f"(file has only {len(lines)} lines)"
        return "\n".join(f"{i:>6}\t{line[:2000]}" for i, line in enumerate(chunk, max(offset, 1)))

    @tool
    def Edit(file_path: str, old_string: str, new_string: str, replace_all: bool = False) -> str:
        """Replace old_string with new_string in a file. Read the file first. old_string must match the file exactly, including indentation, and must be unique unless replace_all is true."""
        p = s.path(file_path)
        if not p.is_file():
            edit_failure("no_file", "file not found")
        if p not in s.read:
            edit_failure("not_read", "file must be Read before editing")
        if old_string == new_string:
            edit_failure("no_change", "old_string and new_string are identical")
        text = p.read_text()
        n = text.count(old_string) if old_string else 0
        if n == 0:
            edit_failure("not_found", "old_string not found in file")
        if n > 1 and not replace_all:
            edit_failure("not_unique", f"old_string matches {n} times; add more context or set replace_all")
        text = text.replace(old_string, new_string, -1 if replace_all else 1)
        p.write_text(text)
        lines = text.splitlines()
        start = text[:text.find(new_string)].count("\n") if new_string else 0
        lo, hi = max(start - 4, 0), min(start + new_string.count("\n") + 5, len(lines))
        return f"Edited {file_path}:\n" + "\n".join(f"{i + 1:>6}\t{lines[i]}" for i in range(lo, hi))

    @tool
    def Write(file_path: str, content: str) -> str:
        """Create a file or overwrite it with content. Read an existing file before overwriting it."""
        p = s.path(file_path)
        if p.exists() and p not in s.read:
            edit_failure("not_read", "file must be Read before overwriting")
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content)
        s.read.add(p)
        return f"Wrote {len(content.splitlines())} lines to {file_path}"

    @tool
    def Grep(pattern: str, path: str = ".", glob: str | None = None, output_mode: str = "files_with_matches",
             case_insensitive: bool = False, context: int = 0, head_limit: int = 100) -> str:
        """Search file contents with a regular expression (ripgrep). output_mode: files_with_matches, content (with line numbers) or count. glob filters files, e.g. "*.py"."""
        modes = {"files_with_matches": ["-l"], "content": ["-n"], "count": ["-c"]}
        if output_mode not in modes:
            raise ToolError(f"output_mode must be one of {', '.join(modes)}")
        args = ["rg", "--color=never", *modes[output_mode]]
        if case_insensitive:
            args.append("-i")
        if context and output_mode == "content":
            args += ["-C", str(context)]
        if glob:
            args += ["--glob", glob]
        args += ["-e", pattern, "--", s.container_path(path)]
        _, out, err, _ = s.sandbox.exec(f"{shlex.join(args)} | head -n {int(head_limit)}", 30)
        return s.clip(out.strip() or err.strip() or "No matches")

    @tool
    def Glob(pattern: str, path: str = ".") -> str:
        """Find files matching a glob pattern such as "**/*.py". Newest first, at most 100."""
        base = s.path(path)
        files = sorted((f for f in base.glob(pattern) if f.is_file()), key=lambda f: f.stat().st_mtime, reverse=True)[:100]
        return "\n".join(str(f.relative_to(s.root)) for f in files) or "No files found"

    @tool
    def Bash(command: str, timeout: int = 60) -> str:
        """Run a bash command in /workspace (Python 3.10 with pandas and numpy, no network). Returns the exit code, stdout and stderr. timeout is in seconds, at most 120."""
        limit = max(1, min(timeout, 120))
        start = time.time()
        code, out, err, timed_out = s.sandbox.exec(command, limit)
        s.bash_log.append({"command": command, "timeout": limit, "exit_code": code, "timed_out": timed_out,
                           "seconds": round(time.time() - start, 2), "stdout_chars": len(out), "stderr_chars": len(err)})
        return s.clip(f"exit code: {code}{' (timed out)' if timed_out else ''}\nstdout:\n{out}\nstderr:\n{err}")

    tools = {t.name: t for t in [Read, Edit, Write, Grep, Glob, Bash]}
    return [tools[n] for n in names]
