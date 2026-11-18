def is_nested(string):
    # Initialize a counter to track the depth of nested brackets
    depth = 0

    # Iterate through the string to count the number of opening and closing brackets
    for char in string:
        if char == '[':
            depth += 1
        elif char == ']':
            depth -= 1

    # Check if the string has an equal number of opening and closing brackets
    if depth != 0:
        return False

    # Track the depth of nested brackets by incrementing and decrementing the counter
    for char in string:
        if char == '[':
            depth += 1
        elif char == ']':
            depth -= 1
        # If at any point the counter is greater than 1, it indicates a nested bracket
        if depth > 1:
            return True

    return False