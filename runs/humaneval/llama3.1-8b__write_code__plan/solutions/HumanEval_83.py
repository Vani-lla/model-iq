import math

def starts_one_ends(n):
    # Calculate total n-digit numbers
    total_numbers = 9 * (10 ** (n - 1))

    # Calculate numbers starting with 1
    numbers_starting_with_1 = 1 * (10 ** (n - 1))

    # Calculate numbers ending with 1
    numbers_ending_with_1 = 9 * (10 ** (n - 2))

    # Calculate numbers starting and ending with 1
    numbers_starting_and_ending_with_1 = 1 * (10 ** (n - 2))

    # Return the total count
    return numbers_starting_with_1 + numbers_ending_with_1 - numbers_starting_and_ending_with_1