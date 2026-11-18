TOOL_RULE = (
    " You MUST submit your code by calling the write_code tool, with the source as a plain string in the `code` argument. "
    "Code written in a normal message is ignored and the task counts as failed."
)

SYSTEM = {
    "function": "You are a Python programmer. Complete the given function. "
    "Call the write_code tool with the full function source, including imports. Do not include the docstring." + TOOL_RULE,
    "class": "You are a Python programmer. Implement the given class skeleton completely. "
    "Call the write_code tool with the full class source, including imports. Do not include the docstrings." + TOOL_RULE,
}

LOOP = (
    " After saving, you may check your solution with the other tools and fix it by calling write_code again. "
    "When you are confident the solution is correct, reply with the single word DONE."
)

PLAN = (
    "Before writing code, list the steps needed to solve this task as a short numbered plan "
    "(for a class: the order in which methods should be implemented and which ones depend on others). Do not write code yet."
)

GO = "Now follow your plan: call the write_code tool with the full source. Code that is not passed to write_code is ignored."
