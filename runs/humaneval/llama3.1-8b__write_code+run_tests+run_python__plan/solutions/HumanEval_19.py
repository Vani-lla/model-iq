from typing import List

def sort_numbers(numbers: str) -> str:
    # Split the input string into a list of numbers
    num_list = numbers.split()
    
    # Replace the number strings with their corresponding integer values
    num_dict = {'zero': 0, 'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9}
    num_list = [num_dict[num] for num in num_list]
    
    # Sort the list of numbers
    num_list.sort()
    
    # Join the sorted numbers back into a string
    sorted_str = ' '.join([str(num) for num in num_list])
    return sorted_str