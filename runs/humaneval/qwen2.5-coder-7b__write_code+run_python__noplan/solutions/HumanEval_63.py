def fibfib(n: int) -> int:
    if n == 0 or n == 1:
        return 0
    elif n == 2:
        return 1
    else:
        fibfib_cache = [0, 0, 1] + [0] * (n - 2)
        for i in range(3, n + 1):
            fibfib_cache[i] = fibfib_cache[i - 1] + fibfib_cache[i - 2] + fibfib_cache[i - 3]
        return fibfib_cache[n]