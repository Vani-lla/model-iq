import argparse
import json
import re
import subprocess
import time
import urllib.request
from datetime import datetime
from pathlib import Path

from langchain_core.messages import messages_to_dict
from langchain_ollama import ChatOllama

from types import SimpleNamespace

from . import agent_cc, data, plain, repo, sandbox

BENCHES = {
    "function": SimpleNamespace(
        runs=Path("runs/sreval"),
        load=lambda cfg, subset, limit: data.load(cfg["sreval_commit"], subset, limit),
        runner=lambda condition: plain.run_task if condition == "plain" else agent_cc.run_task,
        evaluate=lambda task, turn, code, cfg: sandbox.evaluate(code, turn.test, cfg["image"], cfg["eval_timeout"]),
    ),
    "repo": SimpleNamespace(runs=repo.RUNS, load=repo.load, runner=repo.runner, evaluate=repo.evaluate),
}


def model_digest(model):
    tags = json.load(urllib.request.urlopen("http://localhost:11434/api/tags"))["models"]
    return next((m["digest"] for m in tags if m["name"] in (model, model + ":latest")), None)


def run_info(model, condition, cfg):
    git = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    image = subprocess.run(["docker", "image", "inspect", "-f", "{{.Id}}", cfg["image"]], capture_output=True, text=True).stdout.strip()
    return {"model": model, "condition": condition, "digest": model_digest(model), "git_commit": git, "image_id": image,
            "start_time": datetime.now().isoformat(timespec="seconds"), **cfg}


def server_env():
    for proc in Path("/proc").iterdir():
        try:
            argv = (proc / "cmdline").read_bytes().split(b"\0")
            if Path(argv[0].decode()).name == "ollama" and argv[1] == b"serve":
                return dict(kv.split("=", 1) for kv in (proc / "environ").read_bytes().decode(errors="replace").split("\0") if "=" in kv)
        except (OSError, IndexError):
            continue
    return None


def check_ollama(cfg):
    if "ollama_env" not in cfg:
        return None
    env = server_env()
    if env is None or any(env.get(k) != v for k, v in cfg["ollama_env"].items()):
        raise SystemExit(f"The Ollama server is not running with {cfg['ollama_env']}. Start it with ./start_ollama.sh.")
    log = Path(cfg["ollama_log"])
    lines = [l for l in log.read_text(errors="replace").splitlines() if "llama_kv_cache: size" in l] if log.exists() else []
    cache = cfg["ollama_env"]["OLLAMA_KV_CACHE_TYPE"]
    if not lines or not re.search(rf"\(\s*{cfg['num_ctx']} cells", lines[-1]) or f"K ({cache})" not in lines[-1]:
        raise SystemExit(f"Could not confirm a {cache} KV cache with num_ctx {cfg['num_ctx']} in {log}. Start Ollama with ./start_ollama.sh.")
    return lines[-1].split("llama_kv_cache: ")[-1]


def finished(results, tasks):
    if not results.exists():
        return set()
    rows = [json.loads(line) for line in results.read_text().splitlines()]
    total = {t.hash_id: len(t.turns) for t in tasks}
    done = {h for h in total if sum(r["hash_id"] == h for r in rows) == total[h]}
    results.write_text("".join(json.dumps(r) + "\n" for r in rows if r["hash_id"] in done or r["hash_id"] not in total))
    return done


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bench", choices=list(BENCHES), default="function")
    ap.add_argument("--config")
    ap.add_argument("--tasks", nargs="*", help="hash_ids or task_ids, e.g. BigCodeBench/161")
    ap.add_argument("--models", nargs="*")
    ap.add_argument("--conditions", nargs="*")
    ap.add_argument("--limit", type=int)
    args = ap.parse_args()

    bench = BENCHES[args.bench]
    cfg = json.loads(Path(args.config or ("config_sreval.json" if args.bench == "function" else "config_sreval_repo.json")).read_text())
    tasks = bench.load(cfg, args.tasks or cfg["subset"], args.limit)
    for model in args.models or cfg["models"]:
        llm = ChatOllama(model=model, temperature=cfg["temperature"], seed=cfg["seed"], num_ctx=cfg["num_ctx"],
                         num_predict=cfg["num_predict"], reasoning=cfg["think"], keep_alive="30m")
        llm.invoke("hi")
        kv_cache = check_ollama(cfg)
        for condition in args.conditions or cfg["conditions"]:
            out = bench.runs / f"{model.replace(':', '_').replace('/', '_')}__{condition}"
            out.mkdir(parents=True, exist_ok=True)
            (out / "traces").mkdir(exist_ok=True)
            (out / "config.json").write_text(json.dumps({**run_info(model, condition, cfg), "kv_cache": kv_cache}, indent=2))
            results = out / "results.jsonl"
            done = finished(results, tasks)
            runner = bench.runner(condition)
            for task in tasks:
                if task.hash_id in done:
                    continue
                task_dir = out / task.hash_id
                task_dir.mkdir(exist_ok=True)
                turns, ev = runner(task, llm, condition, cfg, task_dir), None
                while True:
                    try:
                        turn, code, info, trace = turns.send(ev)
                    except StopIteration:
                        break
                    (task_dir / f"turn_{turn.turn_num}.py").write_text(code)
                    eval_start = time.time()
                    if info["end_reason"] == "model_error":
                        ev = {"status": "model_error", "detail": info.get("error", "")}
                    else:
                        ev = bench.evaluate(task, turn, code, cfg)
                    info["eval_seconds"] = round(time.time() - eval_start, 1)
                    row = {"config": condition, "model": model, "hash_id": task.hash_id, "mt_id": task.mt_id, "task_id": task.task_id,
                           "turn": turn.turn_num, "total_turns": len(task.turns), "status": ev["status"],
                           "eval_detail_tail": ev["detail"], **info,
                           "reset_to_reference": bool(cfg.get("reset_on_fail")) and ev["status"] != "pass" and turn.turn_num < len(task.turns)}
                    with results.open("a") as f:
                        f.write(json.dumps(row) + "\n")
                    (out / "traces" / f"{task.hash_id}_turn{turn.turn_num}.json").write_text(json.dumps(messages_to_dict(trace), indent=1))
                    print(f"{model} {condition} {task.task_id} turn {turn.turn_num}: {ev['status']} "
                          f"({info['end_reason']}, {info['llm_calls']} calls, {info['seconds']}s)", flush=True)
                print(f"RUN DONE {model} {condition} {task.task_id}", flush=True)


if __name__ == "__main__":
    main()
