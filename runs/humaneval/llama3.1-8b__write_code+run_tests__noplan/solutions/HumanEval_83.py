def starts_one_ends(n):
    # Calculate the count of n-digit numbers that start with 1
    start_with_1 = 9 * (10 ** (n - 2))

    # Calculate the count of n-digit numbers that end with 1
    end_with_1 = 10 ** (n - 1)

    # Return the total count
    return start_with_1 + end_with_1