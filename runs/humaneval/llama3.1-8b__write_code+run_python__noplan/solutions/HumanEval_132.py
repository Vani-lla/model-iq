def is_nested(string):
    stack = 0
    for char in string:
        if char == '[':
            stack += 1
        elif char == ']':
            if stack > 0:
                stack -= 1
    return stack > 0
