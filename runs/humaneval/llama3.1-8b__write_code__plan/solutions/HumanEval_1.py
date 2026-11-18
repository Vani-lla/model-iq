from typing import List

def separate_paren_groups(paren_string: str) -> List[str]:
    # Remove spaces from the input string
    paren_string = paren_string.replace(' ', '')

    # Find the start and end indices of each group
    groups = []
    stack = []
    start_idx = 0
    for i, char in enumerate(paren_string):
        if char == '(':
            stack.append(i)
        elif char == ')':
            if stack:
                start_idx = stack.pop()
                groups.append(paren_string[start_idx:i+1])
    
    # Return the list of groups
    return groups