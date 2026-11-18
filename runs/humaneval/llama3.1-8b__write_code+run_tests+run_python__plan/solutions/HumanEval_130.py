def tri(n):
    if n % 2 == 0:
        return 1 + n / 2
    else:
        a, b, c = 3, 2, 3
        for _ in range(3, n + 1):
            a, b, c = b, c, a + b + c
        return c