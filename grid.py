import json
from itertools import product
from pathlib import Path

import pandas as pd
from ollama import ResponseError

from agent import build, solve
from tasks import check, load_tasks
from tools import TOOLS

ROOT = Path(__file__).parent
RUNS = ROOT / "runs"


def run_combination(cfg, dataset, model, tools, plan, tasks):
    folder = RUNS / dataset / f"{model.replace(':', '-')}__{'+'.join(tools)}__{'plan' if plan else 'noplan'}"
    (folder / "solutions").mkdir(parents=True, exist_ok=True)
    (folder / "traces").mkdir(exist_ok=True)
    combo = {"dataset": dataset, "model": model, "tools": "+".join(tools), "plan": plan}
    (folder / "config.json").write_text(json.dumps({**combo, **{k: cfg[k] for k in ("max_steps", "temperature", "num_ctx", "num_predict")}}, indent=2))
    results = folder / "results.jsonl"
    done = {json.loads(line)["task_id"] for line in results.open()} if results.exists() else set()
    graph = build(model, tools, plan, cfg)
    for task in tasks:
        if task["task_id"] in done:
            continue
        name = task["task_id"].replace("/", "_")
        try:
            run, messages = solve(graph, task, len(tools) > 1)
            (folder / "traces" / f"{name}.json").write_text(json.dumps([m.model_dump() for m in messages], default=str))
            passed, error, unit_rate = check(task, run["code"]) if run["code"] else (False, "no_code", 0.0)
        except ResponseError:
            run = {"code": "", "seconds": 0, "llm_calls": 0, "input_tokens": 0, "output_tokens": 0, **{f"n_{t}": 0 for t in TOOLS}}
            passed, error, unit_rate = False, "model_error", 0.0
        (folder / "solutions" / f"{name}.py").write_text(run["code"])
        row = {**combo, "task_id": task["task_id"], "passed": passed, "error": error, "unit_pass_rate": unit_rate,
               "prompt_len": len(task["prompt"]), "code_len": len(run.pop("code")), **run}
        with results.open("a") as f:
            f.write(json.dumps(row) + "\n")
        print(folder.name, task["task_id"], passed, error, f"{row['seconds']:.1f}s")


def matrix():
    df = pd.concat(pd.read_json(p, lines=True) for p in RUNS.glob("*/*/results.jsonl"))
    summary = df.groupby(["dataset", "model", "tools", "plan"]).agg(
        tasks=("passed", "size"),
        pass_at_1=("passed", "mean"),
        unit_pass_rate=("unit_pass_rate", "mean"),
        seconds=("seconds", "mean"),
        output_tokens=("output_tokens", "mean"),
        llm_calls=("llm_calls", "mean"),
    ).round(3)
    summary.to_csv(RUNS / "matrix.csv")
    for dataset, part in summary.groupby("dataset"):
        print(f"\n{dataset} pass@1")
        print(part.pass_at_1.unstack(["tools", "plan"]).droplevel("dataset").to_string())


def main():
    cfg = json.loads((ROOT / "config.json").read_text())
    for dataset in cfg["datasets"]:
        tasks = load_tasks(dataset)
        tasks = tasks[: cfg["limit"]] if cfg["limit"] else tasks
        for model, tools, plan in product(cfg["models"], cfg["tools"], cfg["plan"]):
            run_combination(cfg, dataset, model, tools, plan, tasks)
    matrix()


if __name__ == "__main__":
    main()
