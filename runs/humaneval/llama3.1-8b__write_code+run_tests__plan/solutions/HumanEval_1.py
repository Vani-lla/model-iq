from typing import List

def separate_paren_groups(paren_string: str) -> List[str]:
    # Remove spaces from the input string
    paren_string = paren_string.replace(" ", "")
    # Initialize an empty list to store the groups
    groups = []
    # Initialize an empty stack to keep track of the opening parentheses
    stack = []
    # Initialize an empty string to build the current group
    current_group = ""
    # Iterate over the characters in the string
    for char in paren_string:
        # If the character is an opening parenthesis, push it onto the stack
        if char == "(":
            stack.append(char)
            current_group += char
        # If the character is a closing parenthesis, pop the corresponding opening parenthesis from the stack
        elif char == ")":
            if stack:
                stack.pop()
                current_group += char
                # If the stack is empty after popping, it means we have found a complete group
                if not stack:
                    # Add the current group to the list of groups
                    groups.append(current_group)
                    # Reset the current group
                    current_group = ""
        # If the character is not a parenthesis, ignore it
        else:
            continue
    # Add the last group to the list of groups
    if current_group:
        groups.append(current_group)
    # Return the list of groups
    return groups