def is_equal_to_sum_even(n):
    even_numbers = [i for i in range(2, n + 1) if i % 2 == 0]
    return any(sum(combination) == n for combination in itertools.combinations(even_numbers, 4))

import itertools