def fibfib(n: int):
    if n <= 2:
        return 0 if n == 1 else 1
    return fibfib(n-1) + fibfib(n-2) + fibfib(n-3)
