from typing import List

def remove_duplicates(numbers: List[int]) -> List[int]:
    seen = set()
    result = []
    for number in numbers:
        if numbers.count(number) == 1:
            result.append(number)
    return result