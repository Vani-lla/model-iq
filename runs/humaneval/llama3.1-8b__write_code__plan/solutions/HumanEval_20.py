from typing import List, Tuple

def find_closest_elements(numbers: List[float]) -> Tuple[float, float]:
    # Sort the list of numbers
    numbers.sort()
    # Find the minimum difference between adjacent numbers
    min_diff = float('inf')
    # Identify the pair of numbers with the minimum difference
    closest_pair = (numbers[0], numbers[0])
    for i in range(len(numbers) - 1):
        diff = numbers[i + 1] - numbers[i]
        if diff < min_diff:
            min_diff = diff
            closest_pair = (numbers[i], numbers[i + 1])
    return closest_pair