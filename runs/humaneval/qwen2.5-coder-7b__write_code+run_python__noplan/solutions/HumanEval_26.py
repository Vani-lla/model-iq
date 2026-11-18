from typing import List


def remove_duplicates(numbers: List[int]) -> List[int]:
    seen = set()
    result = []
    for number in numbers:
        if number not in seen:
            seen.add(number)
            result.append(number)
    return result

# Test the function
assert remove_duplicates([1, 2, 3, 2, 4]) == [1, 3, 4]