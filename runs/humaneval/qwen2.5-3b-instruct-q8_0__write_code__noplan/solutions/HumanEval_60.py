def sum_to_n(n: int) -> int:
    if n == 1:
        return 1
    return n + sum_to_n(n - 1)
