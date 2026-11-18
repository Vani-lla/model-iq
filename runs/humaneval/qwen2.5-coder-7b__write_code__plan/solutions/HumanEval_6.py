from typing import List


def parse_nested_parens(paren_string: str) -> List[int]:
    def calculate_depth(group: str) -> int:
        current_depth = 0
        max_depth = 0
        for char in group:
            if char == '(':
                current_depth += 1
                max_depth = max(max_depth, current_depth)
            elif char == ')':
                current_depth -= 1
        return max_depth

    groups = paren_string.split()
    depths = [calculate_depth(group) for group in groups]
    return depths

# Test cases
test_cases = {
    '(()()) ((())) () ((())()())': [2, 3, 1, 3],
    '()': [1],
    '(((())))': [4],
    '': [0],
    '() () ()': [1, 1, 1]
}

for input_str, expected_output in test_cases.items():
    assert parse_nested_parens(input_str) == expected_output, f"Test failed for input: {input_str}"

print('All tests passed!')