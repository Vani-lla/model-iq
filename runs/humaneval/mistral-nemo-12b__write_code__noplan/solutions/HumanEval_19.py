from typing import List

def sort_numbers(numbers: str) -> str:
    # Convert the string of numbers to a list of integers
    nums = [int(num) for num in numbers.split()]
    
    # Sort the list of integers
    nums.sort()
    
    # Convert the sorted list of integers back to a string
    sorted_numbers = ' '.join(str(num) for num in nums)
    
    return sorted_numbers

print(sort_numbers('three one five'))