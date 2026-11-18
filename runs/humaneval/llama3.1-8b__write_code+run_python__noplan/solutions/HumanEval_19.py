from typing import List

def sort_numbers(numbers: str) -> str:
    words = numbers.split()
    sorted_words = sorted(words, key=lambda x: ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine'].index(x))
    return ' '.join(sorted_words)