from typing import List


def remove_duplicates(numbers: List[int]) -> List[int]:
    count = {}
    for num in numbers:
        if num in count:
            count[num] += 1
        else:
            count[num] = 1
    result = [num for num in numbers if count[num] == 1]
    return result

# Example usage
print(remove_duplicates([1, 2, 3, 2, 4]))  # Output: [1, 3, 4]