def is_equal_to_sum_even(n):
    def is_sum_even(a, b, c, d):
        return (a + b + c + d) % 2 == 0
    for i in range(2, n + 1, 2):
        for j in range(i + 2, n + 1, 2):
            for k in range(j + 2, n + 1, 2):
                for last in range(k + 2, n + 1, 2):
                    if i + j + k + last == n and is_sum_even(i, j, k, last):
                        return True
    return False