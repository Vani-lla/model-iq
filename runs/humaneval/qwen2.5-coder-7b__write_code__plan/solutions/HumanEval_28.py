from typing import List


def concatenate(strings: List[str]) -> str:
    return ''.join(strings)

# Test cases
def test_concatenate():
    assert concatenate([]) == '', 'Test with empty list failed'
    assert concatenate(['a', 'b', 'c']) == 'abc', 'Test with list of strings failed'

# Run tests
test_concatenate()