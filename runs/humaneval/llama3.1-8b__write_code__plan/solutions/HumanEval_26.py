from typing import List

def remove_duplicates(numbers: List[int]) -> List[int]:
    result = []
    counts = {}
    for num in numbers:
        if num not in counts:
            counts[num] = 1
        else:
            counts[num] += 1
    for num in numbers:
        if counts[num] == 1:
            result.append(num)
    return result