from typing import List

def sort_numbers(numbers: str) -> str:
    numbers_list = [int(num) for num in numbers.split(' ')]
    sorted_numbers_list = sorted(numbers_list)
    sorted_numbers_str = ' '.join(str(num) for num in sorted_numbers_list)
    return sorted_numbers_str