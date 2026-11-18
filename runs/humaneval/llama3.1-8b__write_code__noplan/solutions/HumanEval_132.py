def is_nested(string):
    return any(string.count('[') > string.count(']') for _ in range(len(string)))