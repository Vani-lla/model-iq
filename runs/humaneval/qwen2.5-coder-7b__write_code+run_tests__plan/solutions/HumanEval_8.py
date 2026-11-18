from typing import List, Tuple


def sum_product(numbers: List[int]) -> Tuple[int, int]:
    sum_val = 0
    product_val = 1
    for number in numbers:
        sum_val += number
        product_val *= number
    return sum_val, product_val
