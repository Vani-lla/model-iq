# model-iq — how much harness does a small local model need?

Qwen2.5-Coder 7B (Ollama, local) · LangGraph + LangChain · HumanEval + ClassEval

## Setup
```
pip install langgraph langchain-ollama
ollama pull qwen2.5-coder:7b        # also: qwen2.5-coder:1.5b / 3b / 14b, llama3.1:8b
```
Datasets are downloaded to `data/` on first use (HumanEval from openai/human-eval, ClassEval from FudanSELab/ClassEval).
ClassEval needs a few extra packages for its hidden tests: `nltk gensim python-docx PyPDF2 numpy pandas openpyxl bs4 pillow`.

## Runs
```
python harness.py --dataset humaneval --tools write --max-steps 1 --name baseline   # B0 (original baseline)
python harness.py --tools none                                    # plain completion, no tool protocol
python harness.py --tools write,tests --max-steps 6               # loop with visible-example feedback
python harness.py --tools write,python --max-steps 6              # loop with self-written checks
python harness.py --tools write,tests --max-steps 6 --feedback oracle   # upper bound (hidden-test feedback)
python harness.py --dataset classeval --decompose methods         # method-by-method generation
python harness.py --plan | --no-repair | --model qwen2.5-coder:3b | --seed 1
```
Every run writes `results/<name>.jsonl` (one row per task: pass, error, unit pass rate, seconds, LLM calls,
tool calls by name, input/output tokens), `results/<name>.config.json`, `solutions/<name>/`, `traces/<name>/`.

`results/pilot_canonical.json` — sanity check of the evaluation pipeline on the reference solutions.

## Files
- `tasks.py` — dataset loaders, hidden-test checker (function- and class-level), visible doctest runner
- `tools.py` — `write_code`, `run_python`, `run_tests` (visible or oracle feedback)
- `harness.py` — LangGraph graph with switchable components
- `paper/` — ACL draft (Overleaf)
