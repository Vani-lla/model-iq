from typing import List

def parse_nested_parens(paren_string: str) -> List[int]:
    max_depth = 0
    result = []
    for group in paren_string.split():
        depth = 0
        max_depth_in_group = 0
        for char in group:
            if char == '(':
                depth += 1
                max_depth_in_group = max(max_depth_in_group, depth)
            elif char == ')':
                depth -= 1
        result.append(max_depth_in_group)
    return result