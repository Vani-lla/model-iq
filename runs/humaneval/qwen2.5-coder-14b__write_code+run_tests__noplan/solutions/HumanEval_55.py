def fib(n: int) -> int:
    if n <= 0:
        raise ValueError('n must be a positive integer')
    elif n == 1:
        return 1
    elif n == 2:
        return 1
    else:
        a, b = 1, 1
        for _ in range(2, n):
            a, b = b, a + b
        return b