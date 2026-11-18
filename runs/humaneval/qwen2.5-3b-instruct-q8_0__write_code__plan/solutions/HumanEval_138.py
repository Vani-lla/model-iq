def is_equal_to_sum_even(n):
    if n < 8:
        return False
    elif n % 2 == 0 and n >= 8:
        if (n - 8) % 4 == 0:
            return True
    return False