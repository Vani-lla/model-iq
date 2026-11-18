from typing import List, Tuple


def sum_product(numbers: List[int]) -> Tuple[int, int]:
    if not numbers:
        return (0, 1)
    sum_result = sum(numbers)
    product_result = 1
    for number in numbers:
        product_result *= number
    return (sum_result, product_result)

# Test cases
assert sum_product([]) == (0, 1)
assert sum_product([1, 2, 3, 4]) == (10, 24)