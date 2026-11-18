def correct_bracketing(brackets: str):
    stack = []
    for bracket in brackets:
        if bracket == ">":
            if not stack or stack.pop() != ">":
                return False
        else:
            stack.append("<")
    return not stack

    >>> correct_bracketing("<")
    False
    >>> correct_bracketing("<>")
    True
    >>> correct_bracketing("<<><>>")
    True
    >>> correct_bracketing("><<>")
    False
