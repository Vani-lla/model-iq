from typing import List, Tuple

def sum_product(numbers: List[int]) -> Tuple[int, int]:
    result_sum = 0
    result_product = 1
    for num in numbers:
        result_sum += num
        result_product *= num
    return result_sum, result_product