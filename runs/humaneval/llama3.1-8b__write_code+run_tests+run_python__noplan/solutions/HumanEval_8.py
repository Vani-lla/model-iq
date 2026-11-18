from typing import List, Tuple

def sum_product(numbers: List[int]) -> Tuple[int, int]:
    result = (0, 1)
    for num in numbers:
        result = (result[0] + num, result[1] * num)
    return result