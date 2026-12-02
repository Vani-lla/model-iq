# How much harness does a small local model need?

Local models (Ollama) solving HumanEval (function level) and ClassEval (class level) with a LangGraph agent.
`grid.py` runs every combination from `config.json` and builds a result matrix.

## Setup
```
ollama serve
ollama pull qwen2.5:3b-instruct-q8_0 qwen2.5-coder:7b qwen2.5-coder:14b llama3.1:8b mistral-nemo:12b
pip install langgraph langchain-ollama pandas matplotlib
pip install python-docx openpyxl nltk PyPDF2 gensim   # needed by ClassEval hidden tests
```
Datasets are downloaded to `data/` on first use.

## Tested parameters (`config.json`)
| key | values |
|---|---|
| `datasets` | `humaneval`, `classeval` |
| `models` | `qwen2.5:3b-instruct-q8_0`, `qwen2.5-coder:7b`, `qwen2.5-coder:14b`, `llama3.1:8b`, `mistral-nemo:12b` |
| `tools` | `write_code` alone (single shot) or with `run_tests` (examples from the prompt) and/or `run_python` (own snippets), looping up to `max_steps` |
| `plan` | `false`, `true` (a planning call before coding) |

`limit` > 0 runs only the first tasks of each dataset.

## Run
```
python grid.py
```
Interrupted runs resume where they stopped.

## Layout
- `tasks.py`: dataset loading, hidden-test check, visible examples
- `tools.py`: tools available to the agent
- `prompts.py`: system and planning prompts
- `agent.py`: LangGraph graph and `solve`
- `grid.py`: grid over `config.json`
- `analysis.ipynb`: plots
- `runs/matrix.csv`: aggregated results
- `runs/<dataset>/<model>__<tools>__<plan|noplan>/`: `config.json`, `results.jsonl`, `solutions/`, `traces/`

## SR-Eval experiment (repository level)

**Only one model was tested: `qwen3-coder:30b`.** One seed, temperature 0. The results below say nothing about other models, and the conclusions may not carry over to stronger ones.

Multi-turn code editing on SR-Eval's 89 repository-level Python tasks (377 turns), one run per task. Conditions:
- `plain`: no tools and no agent loop. Each turn is one prompt with the file context, the current code and the new instruction, and the model answers with the full function. One call per turn, about 2.9k input tokens.
- `cc_full`: a Claude-Code-style agent with `Bash`, `Read`, `Grep`, `Glob` and `Edit`. It explores the repository, edits the file and runs tests in a sandbox, looping until it stops calling tools (at most 20 calls or 300 s per turn). About 8.5 calls and 148k input tokens per turn.
- `cc_nobash`: the same agent without `Bash`. It can read and edit but cannot run anything, so it gets no feedback on its own code. About 4.3 calls per turn.
- `cc_write` (whole-file `Write` instead of `Edit`) was **not run**.

After a failed turn the next turn starts from that turn's reference solution (`reset_on_fail`), so the numbers are not comparable to the paper's base context. Full plan in `PLAN_sreval_claude_code_harness.md`, per-condition table in `runs/sreval_repo/report.md`.

### Accuracy against tokens

![Pass rate by turn](figures/pass_by_turn.png)

| condition | pass rate | avg_acc | fully completed | median tokens per task | turn 1 pass | median tokens at turn 1 |
|---|---|---|---|---|---|---|
| plain | 34.5% | 36.5% | 2/89 | 11k | 21.3% | 2.6k |
| cc_nobash | 27.3% | 27.5% | 4/89 | 164k | 30.3% | 25k |
| cc_full | 31.6% | 33.4% | 2/89 | 520k | 31.5% | 101k |

Tokens are input plus output summed over all LLM calls of a task. Agents re-read their context on every call, so input tokens dominate.

### Pareto front

![Pass rate against median tokens per task](figures/pareto.png)

On the whole task, `plain` is the only point on the front: it has the highest pass rate and uses 15 to 45 times fewer tokens than the agents. `cc_nobash` and `cc_full` are both dominated.

On turn 1 alone the picture is different. Agents gain about 10 points (30-31% against 21%), and `cc_nobash` gets nearly all of that for a quarter of `cc_full`'s tokens. So on turn 1 `plain` and `cc_nobash` are both on the front, and `cc_full` is dominated by `cc_nobash`.

The differences between conditions are small compared with the uncertainty. Resampling tasks, plain minus `cc_full` is +2.8 points (95% CI -1.3 to +7.1) and `cc_full` minus `cc_nobash` is +4.3 (-1.1 to +9.5). Only plain against `cc_nobash` (+7.2, 1.6 to 12.9) excludes zero.

### The agents lose after a reset

![Turns 2+ after a pass or a reset](figures/after_reset.png)

| condition | turn 2+ after a passing turn | turn 2+ after a failed turn (reset) |
|---|---|---|
| plain | 43.6% | 36.1% |
| cc_full | 41.4% | 27.4% |
| cc_nobash | 45.5% | 19.4% |

When the model continues from its own working code, the three conditions are close. The agents fall behind after a reset.

### Why the agents lose after a reset

After a reset the workspace holds the reference for the previous turn, so passing needs a real change. Plain must output code, so it always attempts one. An agent can end its turn without changing anything.

| | turns after a reset | no successful `Edit` | pass rate of those | pass rate when it edited |
|---|---|---|---|---|
| plain | 194 | always writes code | - | 36% overall |
| cc_full | 201 | 46 (23%) | 3 of 46 | 52 of 155 (34%) |
| cc_nobash | 211 | 74 (35%) | 3 of 74 | 38 of 137 (28%) |

- When the agent does edit, it passes about as often as plain (34% against 36% for `cc_full`). Most of the gap comes from the turns without an edit.
- Why it does not edit: it declares success with no tool call (for example "I've successfully implemented the method" with the file unchanged, 19 one-call turns in `cc_full`), or its first `Edit` is rejected because a reset marks the file unread and the harness requires a `Read` first (64 errors), or it repeats an identical edit (42 errors), or it hits the call or time limit (10.9% of `cc_full` turns).
- `cc_nobash` is worst because it cannot run the tests and ends turns without an edit more often (35% against 23%).
- After a passing turn, 57% of agent turns make no edit and still pass 42% of the time, because the existing code often already satisfies the next instruction. Not editing is harmless there and costly after a reset.

This is an explanation supported by edit counts and a read of failing traces. No intervention was run to confirm it, and the harness rules and the model's habit of declaring success cannot be separated here.

### The edit tool may be holding the agents back

![Edit tool errors in cc_full](figures/edit_errors.png)

27.6% of `cc_full`'s 518 `Edit` calls returned an error:
- 64: `file must be Read before editing`. The harness requires a `Read` first, and a reset marks the file unread, so the first `Edit` after a reset often fails.
- 42: `old_string and new_string are identical`.
- 35: `old_string not found in file`.

Turns with an `Edit` error passed 27.5% of the time, against 36.4% for turns whose edits all succeeded (confounded by task difficulty). A more forgiving edit tool, such as one that does not require a prior `Read` or that tolerates whitespace differences, or whole-file `Write` (`cc_write`), could close part of the gap to `plain` and lower the token cost. This was not tested, so it is a hypothesis.

### Reproduce
```
./start_ollama.sh
python -m sreval.run --bench repo --models qwen3-coder:30b
python -m sreval.report --bench repo
python -m sreval.figures   # needs matplotlib; writes figures/
```
