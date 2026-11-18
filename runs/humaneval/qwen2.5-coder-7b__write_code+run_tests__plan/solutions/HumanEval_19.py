from typing import List

NUM_TO_WORD = {
    'zero': 0,
    'one': 1,
    'two': 2,
    'three': 3,
    'four': 4,
    'five': 5,
    'six': 6,
    'seven': 7,
    'eight': 8,
    'nine': 9
}

WORD_TO_NUM = {word: num for num, word in NUM_TO_WORD.items()}


def sort_numbers(numbers: str) -> str:
    words = numbers.split()
    num_values = [WORD_TO_NUM[word] for word in words]
    num_values.sort()
    sorted_words = [NUM_TO_WORD[num] for num in num_values]
    return ' '.join(sorted_words)