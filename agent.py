import json
import time
from typing import Annotated, TypedDict

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_ollama import ChatOllama
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode

from prompts import GO, LOOP, PLAN, SYSTEM
from tools import STATE, TOOLS


class State(TypedDict):
    messages: Annotated[list, add_messages]
    steps: int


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
    return AIMessage("", tool_calls=[{"name": call["name"], "args": args, "id": "call_0"}], usage_metadata=message.usage_metadata)


def build(model, tools, plan, cfg):
    llm = ChatOllama(model=model, temperature=cfg["temperature"], num_ctx=cfg["num_ctx"], num_predict=cfg["num_predict"], seed=0)
    coder = llm.bind_tools([TOOLS[name] for name in tools])
    max_steps = cfg["max_steps"] if len(tools) > 1 else 1

    def planner(state):
        return {"messages": [HumanMessage(PLAN), llm.invoke(state["messages"] + [HumanMessage(PLAN)]), HumanMessage(GO)]}

    def agent(state):
        return {"messages": [as_tool_call(coder.invoke(state["messages"]))], "steps": state["steps"] + 1}

    def after_agent(state):
        return "tools" if state["messages"][-1].tool_calls else END

    def after_tools(state):
        return "agent" if state["steps"] < max_steps else END

    g = StateGraph(State)
    g.add_node("agent", agent)
    g.add_node("tools", ToolNode([TOOLS[name] for name in tools]))
    if plan:
        g.add_node("plan", planner)
        g.add_edge(START, "plan")
        g.add_edge("plan", "agent")
    else:
        g.add_edge(START, "agent")
    g.add_conditional_edges("agent", after_agent, ["tools", END])
    g.add_conditional_edges("tools", after_tools, ["agent", END])
    return g.compile()


def solve(graph, task, loop):
    STATE.update(task=task, code="")
    system = SYSTEM[task["kind"]] + (LOOP if loop else "")
    start = time.time()
    messages = graph.invoke({"messages": [SystemMessage(system), HumanMessage(task["prompt"])], "steps": 0})["messages"]
    ai = [m for m in messages if isinstance(m, AIMessage)]
    calls = [c["name"] for m in ai for c in m.tool_calls]
    return {
        "code": STATE["code"],
        "seconds": time.time() - start,
        "llm_calls": len(ai),
        "input_tokens": sum(m.usage_metadata["input_tokens"] for m in ai),
        "output_tokens": sum(m.usage_metadata["output_tokens"] for m in ai),
        **{f"n_{name}": calls.count(name) for name in TOOLS},
    }, messages
