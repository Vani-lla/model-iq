def fib4(n: int):
    fib4_sequence = [0, 0, 2, 0]
    if n < len(fib4_sequence):
        return fib4_sequence[n]
    else:
        for i in range(4, n + 1):
            fib4_sequence.append(sum(fib4_sequence[-4:]))
        return fib4_sequence[-1]
