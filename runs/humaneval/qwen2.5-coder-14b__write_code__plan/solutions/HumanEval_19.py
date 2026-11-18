from typing import List

def sort_numbers(numbers: str) -> str:
    number_map = {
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
    
    # Split the input string into individual number words
    number_words = numbers.split()
    
    # Convert each number word to its numeric value
    numeric_values = [number_map[word] for word in number_words]
    
    # Sort the numeric values
    sorted_numeric_values = sorted(numeric_values)
    
    # Convert the sorted numeric values back to number words
    sorted_number_words = [list(number_map.keys())[value] for value in sorted_numeric_values]
    
    # Join the sorted number words into a single string
    sorted_string = ' '.join(sorted_number_words)
    
    return sorted_string