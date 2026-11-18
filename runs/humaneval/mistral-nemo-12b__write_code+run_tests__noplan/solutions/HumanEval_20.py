from typing import List, Tuple

def find_closest_elements(numbers: List[float]) -> Tuple[float, float]:
    diff = [abs(numbers[i + 1] - numbers[i]) for i in range(len(numbers) - 1)]
    min_diff = min(diff)
    idx = diff.index(min_diff)
    return (numbers[idx], numbers[idx + 1])


