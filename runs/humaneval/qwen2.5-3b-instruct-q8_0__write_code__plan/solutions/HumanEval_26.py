from typing import List

def remove_duplicates(numbers: List[int]) -> List[int]:
    unique_elements = []
    for number in numbers:
        if number not in unique_elements:
            unique_elements.append(number)
    return unique_elements