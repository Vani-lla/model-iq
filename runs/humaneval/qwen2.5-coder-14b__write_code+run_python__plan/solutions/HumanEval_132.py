def is_nested(string):
    depth = 0
    has_nested = False
    for char in string:
        if char == '[':
            depth += 1
        elif char == ']':
            depth -= 1
        if depth > 1:
            has_nested = True
    return has_nested