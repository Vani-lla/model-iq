def is_nested(string):
    opening_brackets = 0
    closing_brackets = 0
    for char in string:
        if char == '[':
            opening_brackets += 1
        elif char == ']':
            closing_brackets += 1
    if opening_brackets == closing_brackets:
        return False
    for i in range(len(string) - 1):
        if string[i] == '[' and string[i + 1] == ']':
            return True
    return False