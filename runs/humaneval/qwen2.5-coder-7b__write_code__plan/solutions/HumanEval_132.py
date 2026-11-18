def is_nested(string):
    depth = 0
    for char in string:
        if char == '[':
            depth += 1
        elif char == ']':
            depth -= 1
        if depth > 1:
            return True
    return False