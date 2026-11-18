from typing import List, Tuple

def sum_product(numbers: List[int]) -> Tuple[int, int]:
    if not numbers:
        return 0, 1
    result = numbers[0]
    for num in numbers[1:]:
        result *= num
    total = 0
    for num in numbers:
        total += num
    return total, result