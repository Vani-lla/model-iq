"""LangGraph + Ollama harness with switchable components.

Baseline (identical to the first commit):
    python harness.py --dataset humaneval --tools write --max-steps 1 --name baseline
Examples of variants:
    python harness.py --tools none                                      # plain completion, no tool protocol
    python harness.py --tools write,tests --max-steps 6                 # execution feedback loop (visible examples)
    python harness.py --tools write,python --max-steps 6                # self-testing loop (agent writes its own checks)
    python harness.py --tools write,tests --feedback oracle             # upper bound: hidden-test feedback
    python harness.py --dataset classeval --decompose methods           # method-by-method (incremental) generation
    python harness.py --plan                                            # separate planning call before coding
    python harness.py --no-repair                                       # disable JSON->tool-call output repair
"""
import argparse
import json
import re
import time
from pathlib import Path
from typing import Annotated, TypedDict

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage, ToolMessage
from langchain_ollama import ChatOllama
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode
from ollama import ResponseError

import tools as T
from tasks import check, load_tasks

ROOT = Path(__file__).parent
PLAIN = {
    "function": "You are a Python programmer. Complete the given function. "
    "Return the full function source, including imports, in one ```python code block. Do not include the docstring.",
    "class": "You are a Python programmer. Implement the given class skeleton completely. "
    "Return the full class source, including imports, in one ```python code block. Do not include the docstrings.",
}
SYSTEM = {
    "function": "You are a Python programmer. Complete the given function. "
    "Call the write_code tool with the full function source, including imports. Do not include the docstring.",
    "class": "You are a Python programmer. Implement the given class skeleton completely. "
    "Call the write_code tool with the full class source, including imports. Do not include the docstrings.",
}
LOOP_HINT = (
    " After saving, you may check your solution with the other tools and fix it by calling write_code again. "
    "When you are confident the solution is correct, reply with the single word DONE."
)
PLAN_PROMPT = (
    "Before writing code, list the steps needed to solve this task as a short numbered plan "
    "(for a class: the order in which methods should be implemented and which ones depend on others). Do not write code yet."
)


class State(TypedDict):
    messages: Annotated[list, add_messages]
    steps: int


def as_tool_call(message):
    """Output repair: small models often print the tool call as JSON text instead of a structured call."""
    if message.tool_calls or not message.content.strip().startswith("{"):
        return message
    try:
        call = json.loads(message.content)
        return AIMessage("", tool_calls=[{"name": call["name"], "args": call["arguments"], "id": "call_0"}],
                         usage_metadata=message.usage_metadata)
    except (json.JSONDecodeError, KeyError, TypeError):
        return message


def extract_code(text):
    blocks = re.findall(r"```(?:python)?\n(.*?)```", text, re.S)
    return max(blocks, key=len) if blocks else text


def build_graph(args):
    tool_list = [T.TOOLS[name] for name in args.tools if name != "none"]
    llm = ChatOllama(model=args.model, temperature=args.temperature, num_ctx=args.num_ctx, seed=args.seed)
    coder = llm.bind_tools(tool_list) if tool_list else llm

    def plan(state):
        return {"messages": [llm.invoke(state["messages"] + [HumanMessage(PLAN_PROMPT)])]}

    def agent(state):
        reply = coder.invoke(state["messages"])
        if not tool_list:  # plain-completion baseline: no tool protocol, code is taken from the markdown block
            T.write_code.invoke({"code": extract_code(reply.content)})
            return {"messages": [reply], "steps": state["steps"] + 1}
        if not args.no_repair:
            reply = as_tool_call(reply)
        return {"messages": [reply], "steps": state["steps"] + 1}

    def after_agent(state):
        last = state["messages"][-1]
        return "tools" if getattr(last, "tool_calls", None) else END

    def after_tools(state):
        return "agent" if state["steps"] < args.max_steps else END

    g = StateGraph(State)
    g.add_node("agent", agent)
    if tool_list:
        g.add_node("tools", ToolNode(tool_list))
    if args.plan:
        g.add_node("plan", plan)
        g.add_edge(START, "plan")
        g.add_edge("plan", "agent")
    else:
        g.add_edge(START, "agent")
    if tool_list:
        g.add_conditional_edges("agent", after_agent, ["tools", END])
        g.add_conditional_edges("tools", after_tools, ["agent", END])
    else:
        g.add_edge("agent", END)
    return g.compile()


def stats(messages):
    ai = [m for m in messages if isinstance(m, AIMessage)]
    calls = [c["name"] for m in ai for c in m.tool_calls]
    usage = [m.usage_metadata or {} for m in ai]
    return {
        "llm_calls": len(ai),
        "tool_calls": len(calls),
        "tool_calls_by_name": {n: calls.count(n) for n in set(calls)},
        "input_tokens": sum(u.get("input_tokens", 0) for u in usage),
        "output_tokens": sum(u.get("output_tokens", 0) for u in usage),
        "tool_errors": sum(1 for m in messages if isinstance(m, ToolMessage) and m.status == "error"),
    }


def system_prompt(task, args):
    if args.tools == ["none"]:
        return PLAIN[task["kind"]]
    return SYSTEM[task["kind"]] + (LOOP_HINT if args.max_steps > 1 else "")


def solve(task, graph, args):
    T.SOLUTION.unlink(missing_ok=True)
    T.CONTEXT.update(task=task, feedback=args.feedback)
    start = time.time()
    if task["kind"] == "class" and args.decompose == "methods":
        messages = []
        for method in task["steps"]:  # incremental generation: one method per graph run, class grows in the workspace
            current = T.current_code() or task["prompt"]
            ask = (f"Class skeleton:\n{task['prompt']}\n\nCurrent implementation:\n{current}\n\n"
                   f"Implement the method `{method}` and save the FULL class (keeping already implemented methods).")
            state = graph.invoke({"messages": [SystemMessage(system_prompt(task, args)), HumanMessage(ask)], "steps": 0})
            messages += state["messages"]
    else:
        state = graph.invoke({"messages": [SystemMessage(system_prompt(task, args)), HumanMessage(task["prompt"])], "steps": 0})
        messages = state["messages"]
    return {"code": T.current_code(), "seconds": time.time() - start, **stats(messages)}, messages


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--dataset", default="humaneval", choices=["humaneval", "classeval"])
    p.add_argument("--model", default="qwen2.5-coder:7b")
    p.add_argument("--tools", default="write", type=lambda s: s.split(","))
    p.add_argument("--max-steps", type=int, default=1, help="max agent (LLM) turns; 1 = single shot")
    p.add_argument("--feedback", default="visible", choices=["visible", "oracle"])
    p.add_argument("--decompose", default="none", choices=["none", "methods"])
    p.add_argument("--plan", action="store_true")
    p.add_argument("--no-repair", action="store_true")
    p.add_argument("--temperature", type=float, default=0.0)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--num-ctx", type=int, default=8192)
    p.add_argument("--limit", type=int, default=0)
    p.add_argument("--name", default=None)
    args = p.parse_args()

    name = args.name or f"{args.dataset}_{args.model.replace(':', '-')}_{'+'.join(args.tools)}_s{args.max_steps}" \
        f"{'_oracle' if args.feedback == 'oracle' else ''}{'_plan' if args.plan else ''}" \
        f"{'_inc' if args.decompose == 'methods' else ''}{'_norepair' if args.no_repair else ''}_seed{args.seed}"
    out = ROOT / "results" / f"{name}.jsonl"
    traces = ROOT / "traces" / name
    solutions = ROOT / "solutions" / name
    for d in (out.parent, traces, solutions):
        d.mkdir(parents=True, exist_ok=True)
    out.write_text("")
    (ROOT / "results" / f"{name}.config.json").write_text(json.dumps(vars(args), indent=2))

    graph = build_graph(args)
    tasks = load_tasks(args.dataset)
    tasks = tasks[: args.limit] if args.limit else tasks
    for task in tasks:
        tid = task["task_id"].replace("/", "_")
        try:
            run, messages = solve(task, graph, args)
            (traces / f"{tid}.json").write_text(json.dumps([m.model_dump() for m in messages], default=str))
            error = None
        except ResponseError:
            run, error = {"code": "", "seconds": 0, "llm_calls": 0, "tool_calls": 0, "tool_calls_by_name": {},
                          "input_tokens": 0, "output_tokens": 0, "tool_errors": 0}, "model_error"
        (solutions / f"{tid}.py").write_text(run["code"])
        if run["code"]:
            passed, error, unit_rate = check(task, run["code"])
        else:
            passed, error, unit_rate = False, error or "no_tool_call", 0.0
        row = {"task_id": task["task_id"], "passed": passed, "error": error, "unit_pass_rate": unit_rate,
               "n_units": len(task["steps"]), "prompt_len": len(task["prompt"]), "code_len": len(run["code"]),
               **{k: v for k, v in run.items() if k != "code"}}
        with out.open("a") as f:
            f.write(json.dumps(row) + "\n")
        print(row["task_id"], passed, error, f"{row['seconds']:.1f}s", f"steps={row['llm_calls']}")


if __name__ == "__main__":
    main()
