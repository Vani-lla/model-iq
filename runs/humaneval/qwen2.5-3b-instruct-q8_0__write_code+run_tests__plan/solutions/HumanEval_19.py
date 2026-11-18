from typing import List

def sort_numbers(numbers: str) -> str:
    numbers_list = [int(num) for num in numbers.split()]  # Step 1
    numbers_list.sort()  # Step 2
    sorted_numbers = ' '.join(str(num) for num in numbers_list)  # Step 3
    return sorted_numbers  # Step 4