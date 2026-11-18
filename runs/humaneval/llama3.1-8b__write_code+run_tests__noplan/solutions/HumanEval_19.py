from typing import List

def sort_numbers(numbers: str) -> str:
    words = numbers.split()
    return ' '.join(sorted(words))
