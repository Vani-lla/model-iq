def fib4(n: int):
    # Initialize base cases
    if n == 0 or n == 2:
        return 0
    elif n == 1:
        return 0
    elif n == 3:
        return 0
    # Initialize a list to store computed values
    fib = [0, 0, 2, 0]
    # Compute fib4(n) for n >= 4
    for i in range(4, n+1):
        fib.append(fib[i-1] + fib[i-2] + fib[i-3] + fib[i-4])
    return fib[n]