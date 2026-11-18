from typing import List

def parse_nested_parens(paren_string: str) -> List[int]:
    # Split the input string into groups
    groups = paren_string.split()

    # Define a function to calculate the depth of nesting for a single group
    def calculate_depth(group: str) -> int:
        depth = 0
        max_depth = 0
        for char in group:
            if char == '(':
                depth += 1
                max_depth = max(max_depth, depth)
            elif char == ')':
                depth -= 1
        return max_depth

    # Use the function to calculate the depth of nesting for each group
    depths = [calculate_depth(group) for group in groups]

    # Return the list of depths
    return depths