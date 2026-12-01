import json
import shutil
import time
from collections import Counter
from typing import Annotated, TypedDict

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage, ToolMessage
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode

from .data import starter_code
from .prompts import agent_system
from .sandbox import Sandbox
from .tools_cc import CONDITIONS, Session, make_tools, tool_error


class State(TypedDict):
    messages: Annotated[list, add_messages]
    calls: int
    deadline: float
    model_error: bool


def as_tool_call(message):
    text = message.content.strip().removeprefix("```json").removesuffix("```").strip()
    if message.tool_calls or not text.startswith("{"):
        return message
    try:
        call = json.loads(text)
    except json.JSONDecodeError:
        return message
    args = call.get("arguments", call.get("parameters"))
    if "name" not in call or args is None:
        return message
    return AIMessage("", tool_calls=[{"name": call["name"], "args": args, "id": "call_0"}],
                     usage_metadata=message.usage_metadata, response_metadata=message.response_metadata)


def invoke(llm, messages, retries=2):
    for attempt in range(retries + 1):
        try:
            return llm.invoke(messages)
        except Exception:
            if attempt == retries:
                raise
            time.sleep(5 * (attempt + 1))


def build(llm, tools, max_calls):
    coder = llm.bind_tools(tools)

    def agent(state):
        try:
            message = as_tool_call(invoke(coder, state["messages"]))
        except Exception as e:
            return {"messages": [AIMessage(f"[model error: {e}]")], "model_error": True}
        return {"messages": [message], "calls": state["calls"] + 1}

    def after_agent(state):
        return "tools" if state["messages"][-1].tool_calls else END

    def after_tools(state):
        return "agent" if state["calls"] < max_calls and time.time() < state["deadline"] else END

    g = StateGraph(State)
    g.add_node("agent", agent)
    g.add_node("tools", ToolNode(tools, handle_tool_errors=tool_error))
    g.add_edge(START, "agent")
    g.add_conditional_edges("agent", after_agent, ["tools", END])
    g.add_conditional_edges("tools", after_tools, ["agent", END])
    return g.compile()


def compact(messages, limit):
    sizes = [m.usage_metadata["total_tokens"] for m in messages if isinstance(m, AIMessage) and m.usage_metadata]
    if not sizes or sizes[-1] < limit:
        return False
    for m in messages[:-1]:
        if isinstance(m, ToolMessage):
            m.content = "[tool output elided]"
    return True


def run_agent(graph, messages, cfg):
    start = time.time()
    state = graph.invoke({"messages": messages, "calls": 0, "deadline": start + cfg["turn_seconds"], "model_error": False},
                         {"recursion_limit": 4 * cfg["max_calls"] + 10})
    last = state["messages"][-1]
    if state["model_error"]:
        end = "model_error"
    elif isinstance(last, AIMessage) and not last.tool_calls:
        end = "no_tool_call"
    else:
        end = "max_calls" if state["calls"] >= cfg["max_calls"] else "wall_clock"
    return state["messages"], state["messages"][len(messages) - 1:], end


def llm_log(trace):
    log = []
    for m in trace:
        if isinstance(m, AIMessage):
            usage, meta = m.usage_metadata or {}, m.response_metadata or {}
            log.append({"input_tokens": usage.get("input_tokens", 0), "output_tokens": usage.get("output_tokens", 0),
                        "seconds": round(meta.get("total_duration", 0) / 1e9, 2),
                        "prefill_seconds": round(meta.get("prompt_eval_duration", 0) / 1e9, 2),
                        "generation_seconds": round(meta.get("eval_duration", 0) / 1e9, 2),
                        "tool_calls": len(m.tool_calls), "error": not usage})
    return log


def tool_log(trace):
    log, pending = [], {}
    for m in trace:
        if isinstance(m, AIMessage):
            pending = {c["id"]: {"name": c["name"], "args": c["args"]} for c in m.tool_calls}
            log += pending.values()
        elif isinstance(m, ToolMessage) and m.tool_call_id in pending:
            entry = pending.pop(m.tool_call_id)
            entry["status"] = "error" if m.status == "error" else "ok"
            entry["output_chars"] = len(str(m.content))
    return log


def summarize(llm, tools, bash, edit_failures=None, truncated=0):
    ok = [c for c in llm if not c["error"]]
    return {
        "llm_calls": len(ok),
        "tool_calls": dict(sorted(Counter(t["name"] for t in tools).items())),
        "edit_failures": dict(edit_failures or {}),
        "bash_timeouts": sum(b["timed_out"] for b in bash),
        "truncated_outputs": truncated,
        "input_tokens": sum(c["input_tokens"] for c in ok),
        "max_input_tokens": max((c["input_tokens"] for c in ok), default=0),
        "output_tokens": sum(c["output_tokens"] for c in ok),
        "llm_log": llm,
        "tool_log": tools,
        "bash_log": bash,
    }


def prepare_function(task, workspace, names):
    (workspace / "solution.py").write_text(starter_code(task))
    return agent_system(names)


def extract_function(task, workspace):
    return (workspace / "solution.py").read_text()


def restore_function(task, workspace, turn):
    path = workspace / "solution.py"
    path.write_text(turn.solution.rstrip("\n") + "\n")
    return path


def run_task(task, llm, condition, cfg, task_dir, prepare=prepare_function, extract=extract_function, restore=restore_function):
    workspace = task_dir / "workspace"
    shutil.rmtree(workspace, ignore_errors=True)
    workspace.mkdir(parents=True)
    names = CONDITIONS[condition]
    system = prepare(task, workspace, names)

    sandbox = Sandbox(workspace, cfg["image"])
    session = Session(workspace, sandbox)
    graph = build(llm, make_tools(session, names), cfg["max_calls"])
    messages = [SystemMessage(system)]
    try:
        for turn in task.turns:
            start = time.time()
            before = extract(task, workspace)
            session.new_turn()
            messages.append(HumanMessage(turn.instruction))
            compacted = compact(messages, cfg["compact_at"] * cfg["num_ctx"])
            messages, trace, end = run_agent(graph, messages, cfg)
            code = extract(task, workspace)
            ev = yield turn, code, {
                "end_reason": end,
                **summarize(llm_log(trace), tool_log(trace), session.bash_log, session.edit_failures, session.truncated),
                "solution_changed": code != before,
                "seconds": round(time.time() - start, 1),
                "compacted": compacted,
            }, trace
            if cfg.get("reset_on_fail") and ev["status"] != "pass":
                session.read.discard(restore(task, workspace, turn).resolve())
    finally:
        sandbox.stop()
