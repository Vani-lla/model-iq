def is_equal_to_sum_even(n):
    even_numbers = [i for i in range(2, n + 1) if i % 2 == 0]
    for i in range(len(even_numbers) - 3):
        for j in range(i + 1, len(even_numbers) - 2):
            for k in range(j + 1, len(even_numbers) - 1):
                if even_numbers[i] + even_numbers[j] + even_numbers[k] + even_numbers[k + 1] == n:
                    return True
    return False