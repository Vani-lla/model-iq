def starts_one_ends(n):
    def count_starting_with_one(n):
        # Base case: single-digit numbers starting with 1
        if n == 1: return 1
        # Recursive case: numbers of n-1 digits starting with 1, followed by any digit
        return 9 * count_starting_with_one(n - 1)

    def count_ending_with_one(n):
        # Base case: single-digit numbers ending with 1
        if n == 1: return 1
        # Recursive case: numbers of n-1 digits, followed by 1
        return 10 ** (n - 1) - 10 ** (n - 2)

    def count_starting_and_ending_with_one(n):
        # Base case: single-digit numbers starting and ending with 1
        if n == 1: return 1
        # Recursive case: numbers of n-1 digits starting with 1, followed by 1, followed by any digit
        return 9 * count_starting_and_ending_with_one(n - 1)

    return count_starting_with_one(n) + count_ending_with_one(n) - count_starting_and_ending_with_one(n)
