from typing import List, Tuple

def rolling_max(numbers: List[int]) -> List[int]:
    max_num = float('-inf')
    result = []
    for num in numbers:
        max_num = max(max_num, num)
        result.append(max_num)
    return result

print(rolling_max([1, 2, 3, 2, 3, 4, 2]))