def fibfib(n: int):
    if n == 0 or n == 1:
        return 0
    elif n == 2:
        return 1
    else:
        memo = {0: 0, 1: 0, 2: 1}
        def fibfib_memo(n):
            if n not in memo:
                memo[n] = fibfib_memo(n-1) + fibfib_memo(n-2) + fibfib_memo(n-3)
            return memo[n]
        return fibfib_memo(n)