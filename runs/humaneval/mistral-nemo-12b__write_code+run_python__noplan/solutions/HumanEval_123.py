def get_odd_collatz(n):
    collatz_sequence = []
    while n != 1:
        collatz_sequence.append(n)
        n = 3 * n + 1 if n % 2 != 0 else n // 2
    return sorted([num for num in collatz_sequence if num % 2 != 0])