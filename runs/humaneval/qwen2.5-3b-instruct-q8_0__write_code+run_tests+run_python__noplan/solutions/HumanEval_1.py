def separate_paren_groups(paren_string: str) -> List[str]:
    stack = []
    groups = []
    for char in paren_string.replace(' ', ''):
        if char == '(':
            stack.append(char)
        elif char == ')' and stack:
            groups.append(''.join(stack))
            stack = stack[:-1]
    return groups
