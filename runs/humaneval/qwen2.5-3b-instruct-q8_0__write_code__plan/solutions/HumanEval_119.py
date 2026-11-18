def match_parens(lst):
    # Check if the total number of opening and closing parentheses is equal.
    if sum(lst) % 2 != 0:
        return 'No'

    # Use a stack to track the balance of parentheses.
    stack = []

    # Iterate through the first string and push opening parentheses onto the stack.
    for char in lst[0]:
        if char == '(':
            stack.append(char)

    # Iterate through the second string and pop from the stack for closing parentheses.
    for char in lst[1]:
        if char == ')':
            if stack:
                stack.pop()
            else:
                return 'No'

    # If the stack is empty at the end, return 'Yes'.
    return 'Yes' if not stack else 'No'