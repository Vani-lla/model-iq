from typing import List, Tuple

def sum_product(numbers: List[int]) -> Tuple[int, int]:
    product = 1
    total = 0
    for num in numbers:
        total += num
        product *= num
    return total, product
