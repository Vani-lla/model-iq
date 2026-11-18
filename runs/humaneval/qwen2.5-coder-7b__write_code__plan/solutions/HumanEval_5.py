from typing import List


def intersperse(numbers: List[int], delimeter: int) -> List[int]:
    if not numbers:
        return []
    result = [numbers[0]]
    for number in numbers[1:]:
        result.extend([delimeter, number])
    return result

# Test cases
def test_intersperse():
    assert intersperse([], 4) == [], "Test with empty list failed"
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3], "Test with [1, 2, 3] and delimeter 4 failed"
    assert intersperse([5], 0) == [5], "Test with single element list failed"
    assert intersperse([10, 20], -1) == [10, -1, 20], "Test with two elements and negative delimeter failed"

# Run tests
test_intersperse()