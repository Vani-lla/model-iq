def is_equal_to_sum_even(n):
    for i in range(1, n):
        for j in range(i, n):
            for k in range(j, n):
                for m in range(k, n):
                    if i + j + k + m == n and i % 2 == 0 and j % 2 == 0 and k % 2 == 0 and m % 2 == 0:
                        return True
    return False