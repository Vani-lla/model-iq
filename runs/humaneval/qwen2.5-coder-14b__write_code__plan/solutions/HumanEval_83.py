def starts_one_ends(n):
    if n == 1:
        return 1  # Only the number 1 fits the criteria for 1-digit numbers

    # Count numbers starting with 1
    start_with_1 = 10**(n-1)

    # Count numbers ending with 1
    end_with_1 = 10**(n-1)

    # Count numbers both starting and ending with 1
    both_start_and_end_with_1 = 10**(n-2)

    # Total count
    total_count = start_with_1 + end_with_1 - both_start_and_end_with_1

    return total_count