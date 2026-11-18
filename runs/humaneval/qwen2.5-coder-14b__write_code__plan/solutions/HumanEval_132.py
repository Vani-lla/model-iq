def is_nested(string):
    depth = 0
    has_nesting = False
    for char in string:
        if char == '[':
            depth += 1
        elif char == ']':
            depth -= 1
        if depth > 1:
            has_nesting = True
    return has_nesting