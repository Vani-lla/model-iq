import numpy as np

def specialFilter(nums):
    def is_odd_first_last(num):
        # Convert the number to a string to easily access the first and last digits
        num_str = str(abs(num))
        # Check if the first and last digits are odd
        return int(num_str[0]) % 2 != 0 and int(num_str[-1]) % 2 != 0

    # Initialize a counter for numbers that meet the condition
    count = 0
    # Iterate over the input array of numbers
    for num in nums:
        # Check if the number is greater than 10 and its first and last digits are odd
        if num > 10 and is_odd_first_last(num):
            # Increment the count if the condition is met
            count += 1
    # Return the count of numbers that meet the condition
    return count