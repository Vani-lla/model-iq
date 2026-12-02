import json
import re
import statistics as st
from collections import Counter, defaultdict
from pathlib import Path

import matplotlib.pyplot as plt

RUNS = Path("runs/sreval_repo")
OUT = Path("figures")
MODEL = "qwen3-coder_30b"
CONDITIONS = {"plain": "#257de0", "cc_full": "#f47230", "cc_nobash": "#00b894"}
INK, MUTED, GRID = "#191919", "#666666", "#e6e6e6"

plt.rcParams.update({"font.size": 10, "axes.edgecolor": MUTED, "axes.labelcolor": INK, "text.color": INK,
                     "xtick.color": MUTED, "ytick.color": MUTED, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": GRID, "axes.axisbelow": True, "savefig.dpi": 160,
                     "savefig.facecolor": "white", "figure.facecolor": "white"})


def load(condition):
    return [json.loads(line) for line in (RUNS / f"{MODEL}__{condition}" / "results.jsonl").read_text().splitlines()]


def rate(rows):
    return 100 * sum(r["status"] == "pass" for r in rows) / len(rows)


def tokens_per_task(rows):
    per_task = defaultdict(int)
    for r in rows:
        per_task[r["hash_id"]] += r["input_tokens"] + r["output_tokens"]
    return st.median(per_task.values())


def finish(fig, name):
    fig.tight_layout()
    fig.savefig(OUT / name)
    plt.close(fig)


def pass_by_turn(data):
    fig, ax = plt.subplots(figsize=(8, 4))
    width = 0.26
    for i, (cond, color) in enumerate(CONDITIONS.items()):
        for turn in range(1, 6):
            rows = [r for r in data[cond] if r["turn"] == turn]
            x = turn + (i - 1) * (width + 0.02)
            ax.bar(x, rate(rows), width, color=color, edgecolor="white", linewidth=1, label=cond if turn == 1 else None)
            ax.text(x, rate(rows) + 1, f"{rate(rows):.0f}", ha="center", fontsize=8)
    ax.set_xticks(range(1, 6), [f"turn {t}\n(n={sum(r['turn'] == t for r in data['plain'])})" for t in range(1, 6)])
    ax.set_ylabel("pass rate, %")
    ax.set_ylim(0, 60)
    ax.grid(axis="x", visible=False)
    ax.legend(frameon=False, ncol=3, loc="upper left")
    ax.set_title("Pass rate by turn: agents lead on turn 1, plain leads after", loc="left", fontsize=11)
    finish(fig, "pass_by_turn.png")


def pareto(data):
    fig, axes = plt.subplots(1, 2, figsize=(9, 4), sharey=True)
    for ax, (title, turn) in zip(axes, [("Whole task (all turns)", None), ("Turn 1 only", 1)]):
        for cond, color in CONDITIONS.items():
            rows = [r for r in data[cond] if turn is None or r["turn"] == turn]
            per_task = defaultdict(int)
            for r in rows:
                per_task[r["hash_id"]] += r["input_tokens"] + r["output_tokens"]
            x, y = st.median(per_task.values()), rate(rows)
            ax.scatter(x, y, s=90, color=color, edgecolor="white", linewidth=2, zorder=3)
            ax.annotate(f"{cond}\n{y:.1f}%", (x, y), textcoords="offset points", xytext=(10, -4), fontsize=9, va="top")
        ax.set_xscale("log")
        ax.set_xlim(1e3, 2e6)
        ax.set_xlabel("median tokens per task (input + output, log scale)")
        ax.set_title(title, loc="left", fontsize=11)
    axes[0].set_ylabel("pass rate, %")
    axes[0].set_ylim(15, 40)
    fig.suptitle("Accuracy against token cost (up and left is better)", x=0.01, ha="left", fontsize=12)
    finish(fig, "pareto.png")


def after_reset(data):
    fig, ax = plt.subplots(figsize=(7, 3.8))
    width = 0.34
    for i, cond in enumerate(CONDITIONS):
        status = {(r["hash_id"], r["turn"]): r["status"] for r in data[cond]}
        later = [r for r in data[cond] if r["turn"] > 1]
        groups = [[r for r in later if status[(r["hash_id"], r["turn"] - 1)] == "pass"],
                  [r for r in later if status[(r["hash_id"], r["turn"] - 1)] != "pass"]]
        for j, (rows, shade) in enumerate(zip(groups, [CONDITIONS[cond], CONDITIONS[cond]])):
            x = i + (j - 0.5) * (width + 0.02)
            ax.bar(x, rate(rows), width, color=shade, alpha=1 if j == 0 else 0.45, edgecolor="white", linewidth=1)
            ax.text(x, rate(rows) + 1, f"{rate(rows):.0f}\nn={len(rows)}", ha="center", fontsize=8)
    ax.set_xticks(range(3), list(CONDITIONS))
    ax.set_ylabel("pass rate, turns 2+, %")
    ax.set_ylim(0, 60)
    ax.grid(axis="x", visible=False)
    ax.set_title("Turns 2+: solid = after a pass, faded = after a fail (reset)", loc="left", fontsize=11)
    finish(fig, "after_reset.png")


def edit_errors():
    errors, calls = Counter(), 0
    for path in (RUNS / f"{MODEL}__cc_full" / "traces").glob("*.json"):
        names = {}
        for m in json.loads(path.read_text()):
            d = m["data"]
            if m["type"] == "ai":
                names.update({tc["id"]: tc["name"] for tc in d.get("tool_calls", [])})
            if m["type"] == "tool" and names.get(d.get("tool_call_id")) == "Edit":
                calls += 1
                text = str(d["content"])
                if text.startswith("Error"):
                    errors[re.sub(r"\d+", "N", text.split(":")[1].split(";")[0].strip())] += 1
    labels, counts = zip(*errors.most_common())
    fig, ax = plt.subplots(figsize=(8, 2.8))
    ax.barh(labels[::-1], counts[::-1], height=0.55, color=CONDITIONS["cc_full"], edgecolor="white")
    for y, c in enumerate(counts[::-1]):
        ax.text(c + 1, y, str(c), va="center", fontsize=9)
    ax.grid(axis="y", visible=False)
    ax.set_xlabel(f"Edit errors in cc_full ({sum(counts)} of {calls} Edit calls)")
    ax.set_title("What goes wrong in Edit calls", loc="left", fontsize=11)
    finish(fig, "edit_errors.png")


def main():
    OUT.mkdir(exist_ok=True)
    data = {c: load(c) for c in CONDITIONS}
    pass_by_turn(data)
    pareto(data)
    after_reset(data)
    edit_errors()


if __name__ == "__main__":
    main()
