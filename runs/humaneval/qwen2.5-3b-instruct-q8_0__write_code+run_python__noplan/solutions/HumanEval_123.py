def get_odd_collatz(n):
    if n == 1:
        return [1]
    sequence = [n]
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        if n % 2 != 0 and n not in sequence:
            sequence.append(n)
    return sorted(sequence)