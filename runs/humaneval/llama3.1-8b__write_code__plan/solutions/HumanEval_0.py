from typing import List

def has_close_elements(numbers: List[float], threshold: float) -> bool:
    # Sort the list of numbers
    numbers.sort()

    # Iterate over the sorted list
    for i in range(len(numbers) - 1):
        # Check each pair of adjacent numbers
        if abs(numbers[i] - numbers[i + 1]) < threshold:
            return True

    # If we've checked all pairs and haven't returned True, return False
    return False
