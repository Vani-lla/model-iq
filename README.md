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
