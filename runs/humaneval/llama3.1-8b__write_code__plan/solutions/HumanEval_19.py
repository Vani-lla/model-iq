from typing import List

def sort_numbers(numbers: str) -> str:
    # Split the input string into a list of numbers
    num_list = numbers.split()
    # Convert the list of strings to a list of integers
    num_list = [int(num) for num in num_list]
    # Sort the list of integers
    num_list.sort()
    # Convert the sorted list of integers back to a list of strings
    num_list = [str(num) for num in num_list]
    # Join the sorted list of strings into a single string
    result = ' '.join(num_list)
    return result