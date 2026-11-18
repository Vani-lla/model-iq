from typing import List

def separate_paren_groups(paren_string: str) -> List[str]:
    # Remove spaces from the input string.
    paren_string = paren_string.replace(' ', '')

    # Initialize an empty list to store the separated groups.
    separated_groups = []

    # Iterate through the string to find groups of parentheses.
    i = 0
    while i < len(paren_string):
        # Check if the group is balanced.
        if is_balanced(paren_string[i:]):
            # Add the group to the list.
            separated_groups.append(paren_string[i:])
            i += len(paren_string[i:])
        else:
            i += 1

    return separated_groups


def is_balanced(s: str) -> bool:
    # Check if the group is balanced.
    stack = []
    for char in s:
        if char == '(':
            stack.append(char)
        elif char == ')':
            if not stack:
                return False
            stack.pop()
    return not stack
