import argparse
import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from .run import BENCHES


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bench", choices=list(BENCHES), default="function")
    ap.add_argument("--config")
    ap.add_argument("--tasks", nargs="*")
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()

    bench = BENCHES[args.bench]
    cfg = json.loads(Path(args.config or ("config_sreval.json" if args.bench == "function" else "config_sreval_repo.json")).read_text())
    tasks = bench.load(cfg, args.tasks or "all", None)
    jobs = [(t, turn) for t in tasks for turn in t.turns]

    def check(job):
        task, turn = job
        ev = bench.evaluate(task, turn, turn.solution, cfg)
        return {"hash_id": task.hash_id, "task_id": task.task_id, "turn": turn.turn_num, **ev}

    turns = []
    with ThreadPoolExecutor(args.workers) as pool:
        for i, r in enumerate(pool.map(check, jobs), 1):
            turns.append(r)
            if i % 25 == 0 or i == len(jobs):
                print(f"{i}/{len(jobs)} checked, {sum(x['status'] == 'pass' for x in turns)} pass", flush=True)

    failed = {r["hash_id"] for r in turns if r["status"] != "pass"}
    valid = [t.hash_id for t in tasks if t.hash_id not in failed]
    out = bench.runs / "reference_check.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"image": cfg["image"], "valid": valid, "turns": turns}, indent=1))
    print(f"turns passing: {sum(r['status'] == 'pass' for r in turns)}/{len(turns)} {dict(Counter(r['status'] for r in turns))}")
    print(f"tasks with every turn passing: {len(valid)}/{len(tasks)}")


if __name__ == "__main__":
    main()
