from typing import List


def mean_absolute_deviation(numbers: List[float]) -> float:
    mean = sum(numbers) / len(numbers)
    mad = sum(abs(x - mean) for x in numbers) / len(numbers)
    return mad

# Test cases
assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0
assert mean_absolute_deviation([1.0, 2.0, 2.0, 4.0, 6.0]) == 1.2
assert mean_absolute_deviation([1.0, 1.0, 1.0, 1.0]) == 0.0
