def is_nested(string):
    def check_depth(depth):
        if depth == 0:
            return False
        return True
    counter = 0
    for char in string:
        if char == '[':
            counter += 1
        elif char == ']':
            counter -= 1
        if counter < 0:
            return False
    return check_depth(counter)