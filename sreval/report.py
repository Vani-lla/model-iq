import argparse
import json
from collections import defaultdict
from pathlib import Path
from statistics import mean

from .run import BENCHES


def metrics(rows):
    tasks = defaultdict(dict)
    for r in rows:
        tasks[r["hash_id"]][r["turn"]] = r
    done = [t for t in tasks.values() if len(t) == next(iter(t.values()))["total_turns"]]
    turns = [r for t in done for r in t.values()]
    if not turns:
        return None
    acc = {}
    for k in range(1, 6):
        passed = [t[k]["status"] == "pass" for t in done if k in t]
        if passed:
            acc[k] = mean(passed)
    edits = [c for r in turns for c in r["tool_log"] if c["name"] in ("Edit", "Write")]
    return {
        "runs": len(done),
        "turns": len(turns),
        **{f"T{k}": acc.get(k) for k in range(1, 6)},
        "avg_acc": mean(acc.values()),
        "fully": mean(all(r["status"] == "pass" for r in t.values()) for t in done),
        "s/turn": mean(r["seconds"] for r in turns),
        "calls/turn": mean(r["llm_calls"] for r in turns),
        "in/turn": mean(r["input_tokens"] for r in turns),
        "out/turn": mean(r["output_tokens"] for r in turns),
        "max_in": max(r["max_input_tokens"] for r in turns),
        "edit_fail": mean(c.get("status") == "error" for c in edits) if edits else None,
        "hit_limit": mean(r["end_reason"] in ("max_calls", "wall_clock") for r in turns),
        "model_err": sum(r["status"] == "model_error" for r in turns),
        "compacted": mean(r.get("compacted", False) for r in turns),
        "run_s": sum(r["seconds"] + r.get("eval_seconds", 0) for r in turns) / len(done),
    }


def fmt(v, key):
    if v is None:
        return "–"
    if key in ("runs", "turns", "max_in", "model_err"):
        return str(v)
    if key in ("in/turn", "out/turn", "s/turn", "run_s"):
        return f"{v:.0f}"
    if key == "calls/turn":
        return f"{v:.1f}"
    return f"{100 * v:.1f}%"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bench", choices=list(BENCHES), default="repo")
    ap.add_argument("--config")
    args = ap.parse_args()
    bench = BENCHES[args.bench]
    cfg = json.loads(Path(args.config or ("config_sreval.json" if args.bench == "function" else "config_sreval_repo.json")).read_text())
    n_tasks = len(bench.load(cfg, cfg["subset"], None))

    keys = ["runs", "T1", "T2", "T3", "T4", "T5", "avg_acc", "fully", "s/turn", "calls/turn", "in/turn", "out/turn",
            "max_in", "edit_fail", "hit_limit", "compacted", "model_err"]
    lines = ["| model | condition | " + " | ".join(keys) + " |", "|" + "---|" * (len(keys) + 2)]
    done = total = 0
    remaining_s = 0.0
    for model in cfg["models"]:
        for condition in cfg["conditions"]:
            path = bench.runs / f"{model.replace(':', '_').replace('/', '_')}__{condition}" / "results.jsonl"
            m = metrics([json.loads(l) for l in path.read_text().splitlines()]) if path.exists() else None
            total += n_tasks
            if m:
                done += m["runs"]
                remaining_s += (n_tasks - m["runs"]) * m["run_s"]
            lines.append(f"| {model} | {condition} | " + " | ".join(fmt(m.get(k) if m else None, k) for k in keys) + " |")
    header = f"**Progress: {done}/{total} runs** ({n_tasks} tasks × {len(cfg['conditions'])} conditions × {len(cfg['models'])} models)"
    if remaining_s:
        header += f"; remaining time for started conditions ≈ {remaining_s / 3600:.1f} h"
    report = header + "\n\n" + "\n".join(lines) + "\n"
    (bench.runs / "report.md").write_text(report)
    print(report)


if __name__ == "__main__":
    main()
