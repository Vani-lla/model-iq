def starts_one_ends(n):
    def count_starting_with_one(n):
        # Count numbers starting with 1
        return 9 * 10**(n-1)

    def count_ending_with_one(n):
        # Count numbers ending with 1
        return 10**(n-1)

    def count_starting_and_ending_with_one(n):
        # Count numbers starting and ending with 1
        return 9 * 10**(n-2) + 10**n

    if n == 1:
        return 1
    else:
        return count_starting_with_one(n) + count_ending_with_one(n) - count_starting_and_ending_with_one(n)