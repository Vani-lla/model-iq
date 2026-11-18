def is_equal_to_sum_even(n):
    if n < 4:
        return False
    even_numbers = [2, 4, 6, 8]
    for i in range(4 ** 4):
        sum_even = 0
        for j in range(4):
            sum_even += even_numbers[i % 4]
            i //= 4
        if sum_even == n:
            return True
    return False