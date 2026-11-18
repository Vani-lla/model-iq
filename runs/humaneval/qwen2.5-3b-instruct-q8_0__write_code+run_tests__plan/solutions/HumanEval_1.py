from typing import List

def separate_paren_groups(paren_string: str) -> List[str]:
    # Remove spaces from the input string.
    paren_string = paren_string.replace(' ', '')
    # Initialize an empty list to store the separated groups.
    groups = []
    # Iterate through the string to find groups of parentheses.
    i = 0
    while i < len(paren_string):
        # Check if the group is balanced.
        if is_balanced(paren_string[i:]):
            # Add the group to the list.
            groups.append(paren_string[i:])
        i += 1
    return groups

# Helper function to check if a string of parentheses is balanced.
def is_balanced(s: str) -> bool:
    balance = 0
    for char in s:
        if char == '(':
            balance += 1
        elif char == ')':
            balance -= 1
        if balance < 0:
            return False
    return balance == 0
"""