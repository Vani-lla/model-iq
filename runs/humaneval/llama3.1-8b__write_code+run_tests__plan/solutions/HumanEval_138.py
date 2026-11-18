import itertools

def is_equal_to_sum_even(n):
    # Check if n is even
    if n % 2 != 0:
        return False

    # Generate all possible combinations of 4 even numbers
    even_numbers = range(2, n, 2)
    combinations = itertools.combinations_with_replacement(even_numbers, 4)

    # Check if any combination sums up to n
    for combination in combinations:
        if sum(combination) == n:
            return True

    # Return False if no combination sums up to n
    return False