from typing import List
def parse_nested_parens(paren_string: str) -> List[int]:
    groups = paren_string.split(' ')  # Split the string into groups
    results = []
    for group in groups:
        depth = 0
        max_depth = 0
        for char in group:
            if char == '(':
                depth += 1
                max_depth = max(max_depth, depth)
            elif char == ')':
                depth -= 1
    results.append(max_depth)
    return results
