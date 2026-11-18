from typing import List

def rescale_to_unit(numbers: List[float]) -> List[float]:
    min_num = min(numbers)
    max_num = max(numbers)
    range_num = max_num - min_num
    if range_num == 0:
        raise ValueError("All numbers in the list are the same. Cannot rescale to unit range.")
    return [(num - min_num) / range_num for num in numbers]