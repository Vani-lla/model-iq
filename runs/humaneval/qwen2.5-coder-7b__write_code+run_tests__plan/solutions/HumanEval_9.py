from typing import List, Tuple


def rolling_max(numbers: List[int]) -> List[int]:
    rolling_max_list = []
    current_max = float('-inf')
    for number in numbers:
        current_max = max(current_max, number)
        rolling_max_list.append(current_max)
    return rolling_max_list
