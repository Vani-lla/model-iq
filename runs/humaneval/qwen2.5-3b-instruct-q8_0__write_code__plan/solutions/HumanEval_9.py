from typing import List, Tuple

def rolling_max(numbers: List[int]) -> List[int]:
    # Initialize an empty list to store the rolling maximum values.
    rolling_max_values = []

    # Iterate through the given list of numbers.
    for i, num in enumerate(numbers):
        # For each number, find the maximum value encountered so far.
        max_value = max(numbers[:i+1])
        # Append this maximum value to the rolling maximum list.
        rolling_max_values.append(max_value)

    # Return the rolling maximum list.
    return rolling_max_values