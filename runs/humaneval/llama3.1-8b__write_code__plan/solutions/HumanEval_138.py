import itertools

def is_equal_to_sum_even(n):
    if n <= 0:
        return False
    even_numbers = [i for i in range(2, n, 2)]
    for combination in itertools.combinations_with_replacement(even_numbers, 4):
        if sum(combination) == n:
            return True
    return False