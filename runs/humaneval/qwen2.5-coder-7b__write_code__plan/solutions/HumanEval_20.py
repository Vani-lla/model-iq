from typing import List, Tuple


def find_closest_elements(numbers: List[float]) -> Tuple[float, float]:
    # Sort the list of numbers
    numbers.sort()

    # Initialize variables to keep track of the smallest difference and the corresponding pair of numbers
    smallest_diff = float('inf')
    closest_pair = (None, None)

    # Iterate through the sorted list and compare each pair of adjacent numbers
    for i in range(len(numbers) - 1):
        diff = numbers[i + 1] - numbers[i]
        if diff < smallest_diff:
            smallest_diff = diff
            closest_pair = (numbers[i], numbers[i + 1])

    # Return the pair of numbers with the smallest difference in ascending order
    return closest_pair
