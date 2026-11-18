from typing import List

def separate_paren_groups(paren_string: str) -> List[str]:
    # Remove all spaces from the input string.
    paren_string = paren_string.replace(' ', '')

    # Initialize an empty list to store the separated groups.
    separated_groups = []

    # Iterate through the string to find groups of nested parentheses.
    i = 0
    while i < len(paren_string):
        group = []
        open_braces = 0
        close_braces = 0
        # Check if the current character is an open brace.
        if paren_string[i] == '(':
            open_braces += 1
            group.append(paren_string[i])
            i += 1
            while i < len(paren_string):
                if paren_string[i] == '(':
                    open_braces += 1
                    group.append(paren_string[i])
                    i += 1
                elif paren_string[i] == ')':
                    close_braces += 1
                    group.append(paren_string[i])
                    i += 1
                if open_braces == close_braces:
                    break
            if open_braces == close_braces:
                separated_groups.append(''.join(group))
    return separated_groups
