import re
import time

from langchain_core.messages import HumanMessage, SystemMessage

from .agent_cc import invoke, llm_log, summarize
from .prompts import PLAIN_SYSTEM, plain_edit, plain_task

FENCE = re.compile(r"```(?:python|py)?[ \t]*\n(.*?)```", re.S | re.I)


def function_prompt(task, turn, previous):
    return plain_task(turn.instruction) if turn.turn_num == 1 else plain_edit(previous, turn.instruction)


def run_task(task, llm, condition, cfg, task_dir, prompt=function_prompt, system=PLAIN_SYSTEM):
    code = ""
    for turn in task.turns:
        messages = ([SystemMessage(system)] if system else []) + [HumanMessage(prompt(task, turn, code))]
        start = time.time()
        info = {"end_reason": "no_tool_call", "llm_calls": 1, "protocol_failure": False}
        try:
            reply = invoke(llm, messages)
        except Exception as e:
            info["end_reason"] = "model_error"
            ev = yield turn, code, {**info, **summarize([], [], []), "error": str(e), "seconds": round(time.time() - start, 1)}, messages
            if cfg.get("reset_on_fail"):
                code = turn.solution
            continue
        blocks = FENCE.findall(reply.content)
        if blocks:
            code = blocks[-1].strip() + "\n"
        else:
            info["protocol_failure"] = True
        ev = yield turn, code, {**info, **summarize(llm_log([reply]), [], []),
                                "seconds": round(time.time() - start, 1)}, messages + [reply]
        if cfg.get("reset_on_fail") and ev["status"] != "pass":
            code = turn.solution
