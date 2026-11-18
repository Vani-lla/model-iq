from typing import List
def sort_numbers(numbers: str) -> str:
    numbers_list = [int(num) for num in numbers.split()]  # Step 1
    sorted_numbers_list = sorted(numbers_list)  # Step 2
    sorted_numbers_str = ' '.join(str(num) for num in sorted_numbers_list)  # Step 3
    return sorted_numbers_str  # Step 4