def fib4(n: int):
    base_cases = {0: 0, 1: 0, 2: 2, 3: 0}
    if n in base_cases:
        return base_cases[n]
    for i in range(4, n + 1):
        base_cases[i] = sum(base_cases.get(i - j, 0) for j in range(1, 5))
    return base_cases[n]