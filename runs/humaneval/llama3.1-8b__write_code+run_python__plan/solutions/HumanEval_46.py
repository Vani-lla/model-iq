def fib4(n: int):
    fib4_sequence = [0, 0, 2, 0]
    while len(fib4_sequence) <= n:
        fib4_sequence.append(fib4_sequence[-1] + fib4_sequence[-2] + fib4_sequence[-3] + fib4_sequence[-4])
    return fib4_sequence[n]