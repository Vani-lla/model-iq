# Implementation plan: SR-Eval (Python) with a Claude-Code-style tool harness

**Repo:** `Vani-lla/model-iq` (existing LangGraph + `langchain-ollama` harness).
**Goal:** run **one** experiment on SR-Eval's Python function-level tasks with local models ≥14B served by Ollama. The agent works through multi-turn user instructions, one turn at a time, in a persistent workspace. It uses a Claude-Code-style tool set: `Bash`, `Read`, `Grep`, `Glob`, `Edit` (str_replace).
**GPU time is scarce.** Everything that does not need the GPU (sandbox, data, tools, evaluator, oracle dry run) must be finished and verified before any model run.

---

## 0. Background the implementer needs

### SR-Eval data (verified in `AjaxZhan/SR-Eval`)
- File `dataset/python_function.jsonl` has **142 tasks** and **560 turns** in total: 66 tasks with 4 turns, 42 with 3, 34 with 5.
- Tasks are derived from BigCodeBench-Hard. 140 of 142 use the entry point `task_func`.
- Record schema:
  ```
  {hash_id, total_turn, mt_id, metadata: {task_id, source},
   turn_datas: [{turn_num, instruction, solution, test}, ...]}
  ```
- **`instruction`, turn 1:** the full task description, ending with `You should write self-contained code starting with: ```<imports + def line>```` (present in all 142).
- **`instruction`, turns 2–N:** short refinements, e.g. "Ensure the function raises a FileNotFoundError with message ... if ...".
- **`solution`:** the reference code after this turn (full file).
- **`test`:** a `unittest` module with `class TestCases(unittest.TestCase)` for **this turn only**. It is designed to fail on the previous turn's reference.
- **Official metrics** (`evaluation/eval.py`):
  - per-turn accuracy for each turn index 1..5;
  - `avg_acc` = mean over turn indices of per-index accuracy;
  - `fully_completed` = share of tasks where every turn passes.
  - Each turn is scored only against its own `test`, using the code produced at that turn.
- **Official sandbox:** `bigcodebench.eval.untrusted_check(code + "\n" + test, ...)`. Dependencies are in `environment/python_func/Requirements/requirements-eval.txt`: 73 pinned packages for Python 3.10, e.g. numpy 1.21.2, pandas 2.0.3, matplotlib 3.7.0, keras 2.11.0.
- Libraries imported in turn-1 starter code, most frequent first: pandas (50 tasks), matplotlib (40), os (39), numpy (37), datetime, sklearn, random, csv, re, json, scipy, requests, seaborn, nltk, …
- **Repository-level Python** (89 tasks, DevEval-based) is **out of scope** for v1. It needs the DevEval source repositories from Zenodo plus a conda environment (see §9).

### Existing repo pieces to reuse
- `agent.py`: LangGraph graph, `ChatOllama`, and `as_tool_call` (JSON-in-text → tool call repair). Keep the repair.
- `grid.py` / `config.json`: resumable grid runner pattern (one folder per configuration, `results.jsonl`, `solutions/`, `traces/`). Copy the pattern.
- Do **not** break the existing HumanEval/ClassEval code. Put all new code under a new package `sreval/`.

---

## 1. Experimental design (implement exactly this; extras are optional)

### Conditions (priority order: run C1 and C0 first, then C2, then C3 if time remains)

| ID | Name | Tools | What it isolates |
|---|---|---|---|
| C0 | `plain` | none; SR-Eval "Code Edit" prompting (previous code + new instruction, answer in one ```python block) | reproduces the paper's protocol; non-agentic baseline |
| C1 | `cc_full` | Bash, Read, Grep, Glob, Edit | Claude-Code-style agent |
| C2 | `cc_nobash` | Read, Grep, Glob, Edit | effect of execution (Bash) |
| C3 | `cc_write` | Bash, Read, Grep, Glob, **Write** (whole-file overwrite) instead of Edit | effect of the edit interface |


### Models
Configurable list in `config_sreval.json`. Defaults:
- `qwen3-coder:30b` (Qwen3-Coder 30B-A3B MoE, coding-agent model)
- `glm-4.7-flash` (GLM-4.7-Flash, about 30B-A3B MoE, coding-agent model from a different lab)

Optional third model: `devstral-small-2:24b` (dense coding-agent model; part of it runs on the CPU, so it is slower). Not yet benchmarked.

Feasibility was measured on the target machine (RX 7800 XT 16 GB, 31 GB RAM, Ollama 0.40, ROCm) on 2026-11-29, with `num_ctx 32768` and thinking off:

| Model | On GPU | Generation | Prefill (19k-token prompt) | Native tool calls |
|---|---|---|---|---|
| `qwen3-coder:30b` | 99% | 31–47 tok/s | ~740 tok/s | yes |
| `glm-4.7-flash` | 99% | 33–42 tok/s | ~380 tok/s | yes |
| `gemma4:31b` (rejected) | 30/61 layers, set by hand | 4–12 tok/s | ~300 tok/s | yes |

`gemma4:31b` runs out of GPU memory with the default layer split and is too slow for the 300 s turn limit. Send one warm-up request after loading each model before timing anything: the first request after a load ran at about 4 tok/s.

### Context across turns
"Base" context: the agent continues from its **own** code. Golden context is not used.

- **C1–C3:** one conversation per task, kept across turns, like a single Claude Code session.
  - The workspace file persists between turns.
  - Each new turn appends a user message with the instruction.
  - Compaction rule: when prompt tokens exceed 70% of `num_ctx`, replace every `ToolMessage` content from **earlier turns** with `"[tool output elided]"`. Keep user messages and final assistant replies.
- **C0:** exactly SR-Eval's `edit` prompt (copy `edit_prompt` and `system_prompt` wording from `evaluation/llm.py`). Turn 1 gets the plain task prompt.

### Decoding
- `temperature 0`, `seed 0`, `num_ctx 32768`, `num_predict 4096` per call.
  - `num_predict 4096`: the largest SR-Eval reference solution is about 1,600 tokens, so whole-file output (C0, C3) fits with room to spare. It also caps runaway repetition at about 100 s.
  - `num_ctx 32768`: the task text is small (at most about 460 tokens of instructions per task). Context is filled by tool output, which is why tool output is capped at 10,000 chars (§4). Going to 64k would push both models partly off the GPU.
- Thinking or reasoning mode **off** (Ollama `think: false`) for all models, for comparability.
- All of this goes in config and is recorded in every run folder.

### Per-turn limits (agent conditions)
- At most **20 LLM calls** per turn and **300 s** wall clock per turn.
- The turn ends when the model replies with no tool call, or a limit is hit. Record which.

---

## 2. Sandbox (Docker) — build first, needs no GPU

One image, used both as the agent's `Bash` environment and as the evaluator.

- **Dockerfile** `sreval/docker/Dockerfile`:
  - `FROM python:3.10-slim`;
  - apt packages needed by the pinned requirements (e.g. `build-essential`, `git`, `ripgrep`, `tesseract-ocr` if `pytesseract` tests need it, `libgl1` for opencv headless if needed);
  - `pip install -r requirements-eval.txt` (copied from SR-Eval) plus `pytest`;
  - `ENV MPLBACKEND=Agg`;
  - an unprivileged user; workdir `/workspace`.
- **Run policy:**
  - `--network none`;
  - memory limit 4 GB;
  - `--pids-limit 256`;
  - CPU limit 2;
  - each **task** gets its own container (started at turn 1, removed after the last turn);
  - the host workspace dir is mounted at `/workspace`.
- **`sreval/sandbox.py`:**
  - `Sandbox.start(task_dir) -> Sandbox`;
  - `exec(cmd: str, timeout: int) -> (exit_code, stdout, stderr, timed_out)`, using `docker exec -w /workspace bash -lc <cmd>`; on timeout kill the process group;
  - `stop()`;
  - `evaluate(code: str, test: str, timeout=60) -> {"status": "pass"|"fail"|"error"|"timeout", "detail": str}`. It runs in a **separate, fresh** container from the same image, never in the agent's workspace, so the agent cannot tamper with evaluation.
  - Evaluation program: `code + "\n\n" + test + "\n\nif __name__ == '__main__':\n    import unittest; unittest.main(verbosity=2)"`.
  - `pass` = exit 0 **and** at least 1 test ran. `fail` = assertion failures. `error` = import, syntax or runtime errors. `timeout` = timed out.
  - Return the last 3,000 characters of output as `detail`.

**Acceptance check S1 (must pass before anything else):**
- Script: `python -m sreval.check_references`.
- For every task and turn, evaluate `turn.solution` against `turn.test`.
- Write `runs/sreval/reference_check.json` with per-turn status.
- Print: number of passing turns out of 560, and number of tasks whose every turn passes.
- **The evaluation subset = tasks whose references pass at every turn.** All metrics are reported on this subset; full-set numbers go in an appendix.
- If more than ~10% fail, fix the image (missing system libraries) before moving on.

---

## 3. Data loader — `sreval/data.py`

- Download `dataset/python_function.jsonl` from `https://raw.githubusercontent.com/AjaxZhan/SR-Eval/main/dataset/python_function.jsonl` to `data/sreval/` if missing. Also allow a local path.
- Dataclasses `Turn(turn_num, instruction, solution, test)` and `Task(hash_id, mt_id, task_id, turns)`.
- `starter_code(task) -> str`:
  - extract the code block after `starting with:` in the turn-1 instruction;
  - append an indented `pass` body to the final `def` line if it has no body;
  - unit-test this on all 142 tasks: the result must parse with `ast.parse`.
- `load(subset: "all" | "valid" | list[hash_id], limit: int | None)`. `valid` reads `reference_check.json`.

---

## 4. Tools — `sreval/tools_cc.py`

Claude-Code-like semantics. Write **original, concise** tool descriptions; do not copy proprietary prompt text.

- Every tool is a LangChain `@tool` that operates on the task's workspace through the `Sandbox`, or on the host-mounted dir for pure file operations.
- All paths are resolved relative to `/workspace`. Reject paths that escape it (`..`, absolute paths outside it).
- Every tool returns a string. Errors are returned as strings beginning with `Error:` (never raised to LangGraph), so the model sees them.

| Tool | Signature | Behaviour |
|---|---|---|
| `Read` | `(file_path, offset: int = 1, limit: int = 2000)` | Returns lines in `cat -n` style (`{lineno:>6}\t{line}`), each line cut at 2,000 chars. Marks the file as *read* in a per-session set. Missing file → `Error: file not found`. |
| `Edit` | `(file_path, old_string, new_string, replace_all: bool = False)` | **Requires a prior `Read` of that file in this session**, else `Error: file must be Read before editing`. `old_string == new_string` → error. Not found → `Error: old_string not found in file`. More than 1 match and not `replace_all` → `Error: old_string matches N times; add more context or set replace_all`. On success writes the file and returns a short snippet (±4 lines) of the edited region with line numbers. Keeps exact whitespace and never strips indentation. |
| `Write` (C3 only) | `(file_path, content)` | Overwrites or creates the file. Same read-before-overwrite rule for existing files. |
| `Grep` | `(pattern, path = ".", glob = None, output_mode = "files_with_matches", case_insensitive = False, context = 0, head_limit = 100)` | Runs `rg` in the sandbox. `output_mode` is one of `files_with_matches`, `content` (with `-n`), `count`. Output truncated to 10,000 chars, with a note when truncated. |
| `Glob` | `(pattern, path = ".")` | Matching paths sorted by modification time, newest first; at most 100. |
| `Bash` | `(command, timeout: int = 60)` | Runs in the sandbox with cwd `/workspace`, timeout capped at 120 s. Returns `exit code`, stdout and stderr. Combined output truncated to the last 10,000 chars (about 3k tokens; 30,000 would let 3 calls fill most of the 32k context), with a note when truncated. Commands that write files are allowed. |

### Per-turn telemetry
Kept in a tools context object:
- calls per tool;
- `Edit` failures broken down by reason;
- `Bash` count, exit codes and timeouts;
- whether `solution.py` changed during the turn (hash before and after).

### Unit tests
`tests/test_tools_cc.py`, no model needed. Cover:
- the Edit uniqueness, not-found, read-before-edit and `replace_all` rules;
- path escape rejection;
- `Read` offset and limit;
- `Grep` modes;
- `Bash` timeout.

---

## 5. Agent — `sreval/agent_cc.py`

### Workspace per task
`runs/sreval/<config>/<hash_id>/workspace/` containing `solution.py` (the starter stub) and nothing else. Hidden tests are never placed in the workspace.

### System prompt
In `sreval/prompts.py`. Short, Claude-Code-like, identical across C1–C3 except for the tool list. It must state:
- you are a coding agent working in `/workspace`; the user's program lives in `solution.py`;
- the user will give requirements one at a time; each message refines or extends the existing code and must not break earlier behaviour unless asked to;
- read a file before editing it; prefer small, targeted edits;
- (C1, C3) you may run Python with Bash to check your work, e.g. write a quick script or asserts; scratch files are allowed but `solution.py` is what is graded;
- when the requested change is done, reply with a one-sentence summary and no tool call.

### Turn message
Turn 1: the full turn-1 instruction. Turns 2..N: the instruction text, verbatim.

### Graph
Reuse the pattern of the existing `agent.py`:
- `agent` node (`ChatOllama.bind_tools`, then `as_tool_call` repair) ⇄ `tools` node (`ToolNode`);
- route to END when there is no tool call or a per-turn limit is hit;
- the state carries messages plus per-turn counters.

### After each turn
1. Copy `solution.py` to `.../<hash_id>/turn_<k>.py`.
2. Evaluate it with `Sandbox.evaluate(code, turn.test)` in a fresh container.
3. Append one JSON line to `results.jsonl` (schema in §7).
4. Save the full turn trace (messages incl. tool calls and results) to `traces/<hash_id>_turn<k>.json`.
5. Continue to the next turn even if this turn failed. This is base context, as in SR-Eval.

### Resume and errors
- **Resume:** skip tasks whose `results.jsonl` already has all turns. A partially finished task is restarted from turn 1, because the conversation state is not persisted.
- **Ollama errors:** retry up to 2 times with backoff, then mark the turn `model_error` and continue.

---

## 6. C0 baseline — `sreval/plain.py`

- No tools.
- Messages: SR-Eval system prompt; turn 1 is the task prompt; turns ≥2 use the `edit_prompt(previous_code, instruction)` template with this model's own previous code.
- Extract the **last** ```python block from the reply. No block counts as a protocol failure and the previous code is kept.
- Evaluate exactly as in §5.

---

## 7. Logging schema (`results.jsonl`, one line per turn)

```json
{"config": "cc_full", "model": "qwen3-coder:30b", "hash_id": "...", "mt_id": 1, "task_id": "BigCodeBench/15",
 "turn": 2, "total_turns": 4, "status": "pass|fail|error|timeout|model_error",
 "eval_detail_tail": "...", "end_reason": "no_tool_call|max_calls|wall_clock|model_error",
 "llm_calls": 5, "tool_calls": {"Read": 1, "Edit": 2, "Bash": 2},
 "edit_failures": {"not_found": 1, "not_unique": 0, "not_read": 0},
 "bash_timeouts": 0, "solution_changed": true,
 "input_tokens": 12345, "output_tokens": 678, "seconds": 41.2, "compacted": false}
```

Each run folder also gets `config.json`: model tag, the digest from `ollama show`, every decoding parameter, git commit, Docker image id and start time.

---

Full tracking (in every row, for every condition):
- `llm_log`: one entry per model call: `input_tokens`, `output_tokens`, `seconds`, `prefill_seconds`, `generation_seconds`, number of `tool_calls`, `error`.
- `tool_log`: one entry per tool call: `name`, full `args`, `status` (`ok` or `error`), `output_chars`.
- `bash_log`: one entry per Bash command: `command`, `timeout`, `exit_code`, `timed_out`, `seconds`, `stdout_chars`, `stderr_chars`.
- Totals (`llm_calls`, `tool_calls`, `input_tokens`, `output_tokens`, `max_input_tokens`) are computed from these logs.
- Full message traces (every prompt, reply, tool call and tool output) go to `traces/<hash_id>_turn<k>.json`.

## 8. Runner, oracle dry run and analysis

### Runner
`python -m sreval.run --config config_sreval.json [--limit N] [--only C1]`. It iterates over models × conditions, writing to `runs/sreval/<model>__<condition>/`.

### Oracle dry run (acceptance check S2, no GPU)
- Implement `FakeOracleModel`, a stand-in for `ChatOllama` with the same `invoke` interface.
- At each turn it:
  1. calls `Read("solution.py")`;
  2. calls `Edit` with `old_string` = the whole current file and `new_string` = the reference `solution` for this turn;
  3. calls `Bash("python -c 'import solution'")`;
  4. replies "done".
- Run it through the **real** graph, tools, sandbox and evaluator on the valid subset.
- **Expected: 100% per-turn pass.** Anything less is a harness bug. Fix it before any GPU run.

### Pilot (first GPU use)
- 10 tasks × C1 × the first model.
- Print the median and 90th-percentile seconds per turn, plus the projected hours for the full grid: `n_turns_valid × n_conditions × n_models × median_sec / 3600`.
- Also print the median and maximum `input_tokens` per call, the share of turns with `compacted = true`, and how many tool outputs were truncated. These show whether 32k context and the 10,000-char cap are enough.
- Stop and report the projection; do not launch the full grid automatically.

### Analysis
`python -m sreval.summarize` writes `runs/sreval/summary.csv` and `summary.md` with, per model × condition:
- **SR-Eval metrics:** per-turn-index accuracy, `avg_acc`, `fully_completed`. Compute them exactly as in `evaluation/eval.py`, so the numbers are comparable to the paper.
- **Agent metrics:**
  - mean tool calls per turn, by tool;
  - Edit failure rate (failed Edit calls / all Edit calls);
  - share of turns with no change to `solution.py`;
  - Bash usage share;
  - tokens per turn and per passed turn;
  - seconds per turn;
  - `end_reason` distribution.
- **Paired tests vs C0 and C1 vs C2/C3 on the same turns:** McNemar (exact) on per-turn pass/fail, Holm-corrected within each model; bootstrap 95% CIs for `avg_acc` differences (resample tasks).
- **First-failure turn:** for each task, the first turn that fails. Plot its distribution per condition.

---

## 8b. Repository-level Python (implemented, `--bench repo`)

- **Data:** `dataset/python_repository.jsonl` (89 tasks, 377 turns, 35 repositories) joined by `task_id` with DevEval's `data.jsonl` (pinned `deveval_commit`), which gives `project_path`, `completion_path`, `signature_position`, `body_position`, `indent` and the test selectors. SR-Eval's published `final_dataset.jsonl` lacks these fields.
- **Sources:** `Souce_Code.zip` from Zenodo record 15580764; only the 35 needed projects are extracted to `data/sreval_repo/Source_Code/`.
- **Image:** `sreval/docker/Dockerfile.repo` (Python 3.9, DevEval's requirement list, pytest 7.4.0, pytest-runner, astor). Pins added to make offline runs work: `zope.interface==6.1`, `zope.deprecation==5.0`, `pyramid-multiauth==1.0.1`.
- **Warm-up:** `python -m sreval.repo warm` runs `setup.py pytest --collect-only` once per repository with network, which caches each repository's dependencies in its `.eggs/`. All later runs are offline.
- **Grading** (`sreval/repo_job.py`, run in a fresh `--network none` container on a clean copy of the repository): SR-Eval's logic. The graded function replaces the original from its decorators to the end of its body (re-indented). The turn's test functions are inserted into the class of DevEval's first test selector (`astor`). Each new test runs with `python setup.py pytest --addopts <file>::<Class>::<test>`. `pass` = all exit 0; `fail` = any exit 1; `error` = other exit codes or setup errors; 60 s limit in total.
- **Agent workspace:** a copy of the repository without `.git`. The target function body is replaced by `pass`, and DevEval's original tests for the function are removed (they test the final behaviour). The system prompt names the target function and file and says only that function is graded. After each turn the function is extracted by AST (with decorators) and graded. `.eggs/*.egg` is on `PYTHONPATH` in agent shells so the repository's tests run directly.
- **Context:** `num_ctx 65536` with a q8_0 KV cache and flash attention (Ollama server settings `OLLAMA_FLASH_ATTENTION=1`, `OLLAMA_KV_CACHE_TYPE=q8_0`; start the server with `./start_ollama.sh`). Repo prompts reached 24.5k tokens in the first test, and at 32k Ollama would silently cut the start of longer prompts. Measured for qwen3-coder:30b: 98% on GPU, 3.3 GB KV cache, 45 tok/s on short prompts, 23 tok/s at 54k tokens, and a fact at the start of a 54k-token prompt was recalled. The runner reads `logs/ollama.log` after the warm-up request and stops unless the loaded KV cache is q8_0 with `num_ctx` cells; the cache line is stored in each run's `config.json`.
- **Reset after a failed turn** (`reset_on_fail: true`): the model continues from its own code while it passes. After a failed turn (any status other than `pass`), the next turn starts from that turn's reference solution: C0's "Previous Code" becomes the reference; in C1–C3 the target file is restored to the original file with the reference in place of the target function, and the file is marked unread so the agent must Read it again before editing. The failed turn still counts as failed; its row has `reset_to_reference: true`. This sits between SR-Eval's "base" context (always own code) and "golden" context (always reference), so numbers are not directly comparable to the paper's base-context results.
- **C0:** SR-Eval's DevEval prompts (`DEVEVAL_DIRECT_TURN1`, `DEVEVAL_EDIT_TURNK`) with the file contents above the function as context, no system prompt.
- **Reference check (S1):** 377/377 turns pass, 89/89 tasks valid. Wrong code is rejected: 15 of 16 sampled wrong solutions fail. The exception is a weak turn-1 test in `jc.parsers.xrandr._parse_mode`, where the empty stub passes.

## 9. Out of scope for v1 (document as future work)

- Java tasks.
- Golden context.
- Multiple seeds.

---

## 10. Order of work and definition of done

1. `sreval/docker/Dockerfile`, `sandbox.py` → **S1 reference check passes** and the valid subset is recorded.
2. `data.py` with the starter-stub unit test.
3. `tools_cc.py` → `pytest tests/test_tools_cc.py` green.
4. `agent_cc.py`, `plain.py`, `run.py` → **S2 oracle dry run = 100%** on the valid subset.
5. Pilot (10 tasks, C1, first model) → time projection printed. **Stop here and report.**
6. After approval: full grid in priority order C1 → C0 → C2 → C3.
7. `summarize.py` → `summary.md`.

**Done** means: S1 and S2 artifacts are committed; tool tests pass; the pilot projection is reported; and README gets a section "SR-Eval experiment" with exact commands to reproduce.

### Constraints
- Python 3.10+ on the host.
- No network access from sandboxes.
- Do not modify SR-Eval data files.
- Pin SR-Eval to a commit hash in `config_sreval.json`.
- Keep the new code independent of the HumanEval/ClassEval pipeline.
