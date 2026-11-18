from typing import List
def rescale_to_unit(numbers: List[float]) -> List[float]:
    # Find the minimum and maximum values in the list.
    min_val = min(numbers)
    max_val = max(numbers)

    # Subtract the minimum value from each number in the list.
    transformed = [(num - min_val) for num in numbers]

    # Divide the result by the range (max - min).
    transformed = [num / (max_val - min_val) for num in transformed]

    return transformed
