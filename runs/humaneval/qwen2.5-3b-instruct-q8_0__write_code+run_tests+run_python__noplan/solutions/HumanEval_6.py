def parse_nested_parens(paren_string: str) -> List[int]:
    stack = []
    max_depth = 0
    current_depth = 0
    result = []
    for char in paren_string:
        if char == '(':
            stack.append(char)
            current_depth += 1
            max_depth = max(max_depth, current_depth)
        elif char == ')':
            stack.pop()
            current_depth -= 1
    result = [max_depth] * len(paren_string.split())
    return result
