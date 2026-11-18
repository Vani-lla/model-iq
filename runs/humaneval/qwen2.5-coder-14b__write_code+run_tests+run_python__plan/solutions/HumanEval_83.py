def starts_one_ends(n):
    if n == 1:
        return 1
    start_with_one = 9 * 10**(n-2)
    end_with_one = 10**(n-1) // 10
    both_start_and_end_with_one = 10**(n-2)
    return start_with_one + end_with_one - both_start_and_end_with_one